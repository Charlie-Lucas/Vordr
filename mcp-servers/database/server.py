"""
Exemple de serveur MCP personnalisé pour interactions avec une base de données.
Ce serveur expose des tools pour exécuter des requêtes SQL de manière sécurisée.
"""

import asyncio
import os
import json
from typing import Any
from mcp import Server, Tool
from mcp.server.stdio import stdio_server
import asyncpg


class DatabaseMCPServer:
    """Serveur MCP pour interactions avec PostgreSQL."""
    
    def __init__(self):
        self.server = Server("database-mcp-server")
        self.pool = None
        
    async def init_db(self):
        """Initialise la connexion à la base de données."""
        database_url = os.getenv("DATABASE_URL")
        if not database_url:
            raise ValueError("DATABASE_URL environment variable is required")
        
        self.pool = await asyncpg.create_pool(database_url)
    
    async def query_database(self, sql: str, params: list = None) -> dict:
        """
        Exécute une requête SQL en lecture seule.
        
        Args:
            sql: La requête SQL (SELECT uniquement)
            params: Paramètres de la requête
        
        Returns:
            Résultat de la requête
        """
        # Sécurité : autoriser uniquement les SELECT
        if not sql.strip().upper().startswith("SELECT"):
            return {
                "error": "Only SELECT queries are allowed",
                "status": "forbidden"
            }
        
        try:
            async with self.pool.acquire() as conn:
                rows = await conn.fetch(sql, *(params or []))
                return {
                    "data": [dict(row) for row in rows],
                    "count": len(rows),
                    "status": "success"
                }
        except Exception as e:
            return {
                "error": str(e),
                "status": "error"
            }
    
    async def get_schema(self, table_name: str = None) -> dict:
        """
        Récupère le schéma de la base de données.
        
        Args:
            table_name: Nom de la table (optionnel)
        
        Returns:
            Schéma de la table ou de toutes les tables
        """
        try:
            async with self.pool.acquire() as conn:
                if table_name:
                    query = """
                        SELECT column_name, data_type, is_nullable
                        FROM information_schema.columns
                        WHERE table_name = $1
                        ORDER BY ordinal_position
                    """
                    rows = await conn.fetch(query, table_name)
                else:
                    query = """
                        SELECT table_name
                        FROM information_schema.tables
                        WHERE table_schema = 'public'
                        ORDER BY table_name
                    """
                    rows = await conn.fetch(query)
                
                return {
                    "data": [dict(row) for row in rows],
                    "status": "success"
                }
        except Exception as e:
            return {
                "error": str(e),
                "status": "error"
            }
    
    def register_tools(self):
        """Enregistre les tools MCP."""
        
        @self.server.tool(
            name="query_database",
            description="Execute a SQL SELECT query against the database",
            input_schema={
                "type": "object",
                "properties": {
                    "sql": {
                        "type": "string",
                        "description": "SQL SELECT query to execute"
                    },
                    "params": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Query parameters (optional)"
                    }
                },
                "required": ["sql"]
            }
        )
        async def query_tool(sql: str, params: list = None):
            return await self.query_database(sql, params)
        
        @self.server.tool(
            name="get_schema",
            description="Get database schema information",
            input_schema={
                "type": "object",
                "properties": {
                    "table_name": {
                        "type": "string",
                        "description": "Name of the table (optional, returns all tables if not provided)"
                    }
                }
            }
        )
        async def schema_tool(table_name: str = None):
            return await self.get_schema(table_name)


async def main():
    """Point d'entrée principal du serveur MCP."""
    mcp_server = DatabaseMCPServer()
    
    # Initialiser la connexion DB
    await mcp_server.init_db()
    
    # Enregistrer les tools
    mcp_server.register_tools()
    
    # Démarrer le serveur MCP
    async with stdio_server() as (read_stream, write_stream):
        await mcp_server.server.run(
            read_stream,
            write_stream,
            mcp_server.server.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
