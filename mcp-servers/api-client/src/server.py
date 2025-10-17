"""
Serveur MCP pour interagir avec des APIs externes.

Ce serveur permet à GitHub Copilot d'effectuer des appels HTTP vers des APIs externes.

POINTS DE PERSONNALISATION :
- API_BASE_URL : URL de base de votre API
- AUTH_TYPE : Type d'authentification ('bearer', 'api-key', 'oauth', 'basic')
- API_TOKEN/API_KEY : Credentials d'authentification
- ALLOWED_ENDPOINTS : Liste des endpoints autorisés (whitelist)
- RATE_LIMIT : Limite de requêtes par minute
"""

import os
import asyncio
import httpx
from typing import Dict, Any, List
from mcp import Server, Tool
from mcp.server.stdio import stdio_server
from datetime import datetime, timedelta

class APIClientMCPServer:
    """Serveur MCP pour appels API externes."""

    def __init__(self):
        self.server = Server("api-client")

        # POINT DE PERSONNALISATION : Configuration
        self.base_url = os.getenv('API_BASE_URL', '')
        self.auth_type = os.getenv('AUTH_TYPE', 'bearer')
        self.token = os.getenv('API_TOKEN', os.getenv('API_KEY', ''))
        self.allowed_endpoints = self._parse_list(os.getenv('ALLOWED_ENDPOINTS', ''))
        self.rate_limit = int(os.getenv('RATE_LIMIT', '100'))
        self.timeout = int(os.getenv('REQUEST_TIMEOUT', '30'))

        # Rate limiting
        self.request_times: List[datetime] = []

        self._register_tools()

    def _parse_list(self, value: str) -> List[str]:
        """Parse une liste depuis une variable d'environnement."""
        return [item.strip() for item in value.split(',') if item.strip()]

    def _check_rate_limit(self) -> bool:
        """Vérifie si la rate limit est respectée."""
        now = datetime.now()
        # Garder seulement les requêtes de la dernière minute
        self.request_times = [t for t in self.request_times if now - t < timedelta(minutes=1)]

        if len(self.request_times) >= self.rate_limit:
            return False

        self.request_times.append(now)
        return True

    def _get_auth_headers(self) -> Dict[str, str]:
        """POINT DE PERSONNALISATION : Authentification."""
        headers = {}

        if self.auth_type == 'bearer':
            headers['Authorization'] = f'Bearer {self.token}'
        elif self.auth_type == 'api-key':
            headers['X-API-Key'] = self.token
        elif self.auth_type == 'basic':
            import base64
            credentials = base64.b64encode(self.token.encode()).decode()
            headers['Authorization'] = f'Basic {credentials}'

        return headers

    def _is_endpoint_allowed(self, endpoint: str) -> bool:
        """Vérifie si l'endpoint est autorisé."""
        if not self.allowed_endpoints:
            return True  # Si pas de whitelist, tout est autorisé

        return endpoint in self.allowed_endpoints

    def _register_tools(self):
        """POINT DE PERSONNALISATION : Outils exposés."""

        @self.server.list_tools()
        async def list_tools():
            return [
                Tool(
                    name="api_get",
                    description="Effectue une requête GET sur l'API",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "endpoint": {
                                "type": "string",
                                "description": "Endpoint de l'API (ex: /users, /products/123)"
                            },
                            "params": {
                                "type": "object",
                                "description": "Paramètres de query string (optionnel)"
                            }
                        },
                        "required": ["endpoint"]
                    }
                ),
                Tool(
                    name="api_post",
                    description="Effectue une requête POST sur l'API",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "endpoint": {
                                "type": "string",
                                "description": "Endpoint de l'API"
                            },
                            "data": {
                                "type": "object",
                                "description": "Données JSON à envoyer"
                            }
                        },
                        "required": ["endpoint", "data"]
                    }
                ),
                Tool(
                    name="api_put",
                    description="Effectue une requête PUT sur l'API",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "endpoint": {
                                "type": "string",
                                "description": "Endpoint de l'API"
                            },
                            "data": {
                                "type": "object",
                                "description": "Données JSON à mettre à jour"
                            }
                        },
                        "required": ["endpoint", "data"]
                    }
                ),
                Tool(
                    name="api_delete",
                    description="Effectue une requête DELETE sur l'API",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "endpoint": {
                                "type": "string",
                                "description": "Endpoint de l'API"
                            }
                        },
                        "required": ["endpoint"]
                    }
                )
            ]

        @self.server.call_tool()
        async def call_tool(name: str, arguments: dict):
            if name == "api_get":
                return await self._handle_get(arguments)
            elif name == "api_post":
                return await self._handle_post(arguments)
            elif name == "api_put":
                return await self._handle_put(arguments)
            elif name == "api_delete":
                return await self._handle_delete(arguments)

            return {"error": f"Tool {name} not found", "status": "error"}

    async def _handle_get(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Gère les requêtes GET."""
        endpoint = args.get('endpoint', '')
        params = args.get('params', {})

        # Validations
        if not self._is_endpoint_allowed(endpoint):
            return {
                "error": f"Endpoint {endpoint} non autorisé",
                "status": "error",
                "allowed_endpoints": self.allowed_endpoints
            }

        if not self._check_rate_limit():
            return {
                "error": f"Rate limit atteinte ({self.rate_limit}/min)",
                "status": "error"
            }

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                headers = self._get_auth_headers()
                url = f"{self.base_url}{endpoint}"

                response = await client.get(url, headers=headers, params=params)
                response.raise_for_status()

                return {
                    "data": response.json(),
                    "status": "success",
                    "status_code": response.status_code
                }
        except httpx.HTTPStatusError as e:
            return {
                "error": f"HTTP {e.response.status_code}: {e.response.text}",
                "status": "error",
                "status_code": e.response.status_code
            }
        except Exception as e:
            return {
                "error": str(e),
                "status": "error"
            }

    async def _handle_post(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Gère les requêtes POST."""
        endpoint = args.get('endpoint', '')
        data = args.get('data', {})

        if not self._is_endpoint_allowed(endpoint):
            return {
                "error": f"Endpoint {endpoint} non autorisé",
                "status": "error"
            }

        if not self._check_rate_limit():
            return {
                "error": f"Rate limit atteinte ({self.rate_limit}/min)",
                "status": "error"
            }

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                headers = self._get_auth_headers()
                headers['Content-Type'] = 'application/json'
                url = f"{self.base_url}{endpoint}"

                response = await client.post(url, headers=headers, json=data)
                response.raise_for_status()

                return {
                    "data": response.json() if response.content else None,
                    "status": "success",
                    "status_code": response.status_code
                }
        except httpx.HTTPStatusError as e:
            return {
                "error": f"HTTP {e.response.status_code}: {e.response.text}",
                "status": "error",
                "status_code": e.response.status_code
            }
        except Exception as e:
            return {
                "error": str(e),
                "status": "error"
            }

    async def _handle_put(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Gère les requêtes PUT."""
        endpoint = args.get('endpoint', '')
        data = args.get('data', {})

        if not self._is_endpoint_allowed(endpoint):
            return {
                "error": f"Endpoint {endpoint} non autorisé",
                "status": "error"
            }

        if not self._check_rate_limit():
            return {
                "error": f"Rate limit atteinte ({self.rate_limit}/min)",
                "status": "error"
            }

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                headers = self._get_auth_headers()
                headers['Content-Type'] = 'application/json'
                url = f"{self.base_url}{endpoint}"

                response = await client.put(url, headers=headers, json=data)
                response.raise_for_status()

                return {
                    "data": response.json() if response.content else None,
                    "status": "success",
                    "status_code": response.status_code
                }
        except httpx.HTTPStatusError as e:
            return {
                "error": f"HTTP {e.response.status_code}: {e.response.text}",
                "status": "error",
                "status_code": e.response.status_code
            }
        except Exception as e:
            return {
                "error": str(e),
                "status": "error"
            }

    async def _handle_delete(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Gère les requêtes DELETE."""
        endpoint = args.get('endpoint', '')

        if not self._is_endpoint_allowed(endpoint):
            return {
                "error": f"Endpoint {endpoint} non autorisé",
                "status": "error"
            }

        if not self._check_rate_limit():
            return {
                "error": f"Rate limit atteinte ({self.rate_limit}/min)",
                "status": "error"
            }

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                headers = self._get_auth_headers()
                url = f"{self.base_url}{endpoint}"

                response = await client.delete(url, headers=headers)
                response.raise_for_status()

                return {
                    "data": response.json() if response.content else None,
                    "status": "success",
                    "status_code": response.status_code
                }
        except httpx.HTTPStatusError as e:
            return {
                "error": f"HTTP {e.response.status_code}: {e.response.text}",
                "status": "error",
                "status_code": e.response.status_code
            }
        except Exception as e:
            return {
                "error": str(e),
                "status": "error"
            }

async def main():
    """Point d'entrée du serveur MCP."""
    server = APIClientMCPServer()
    async with stdio_server() as (read_stream, write_stream):
        await server.server.run(read_stream, write_stream)

if __name__ == "__main__":
    asyncio.run(main())
