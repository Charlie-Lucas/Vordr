# API Client MCP Server

Serveur MCP permettant à GitHub Copilot d'interagir avec des APIs externes.

## Description

Ce serveur expose des outils pour effectuer des appels HTTP (GET, POST, PUT, DELETE) vers des APIs externes. Il inclut :

- Authentification configurable (Bearer, API Key, Basic, OAuth)
- Rate limiting
- Whitelist d'endpoints
- Gestion d'erreurs robuste

## Tools Exposés

### `api_get`

Effectue une requête GET sur l'API.

- **Input**:
  - `endpoint` (string) - Endpoint de l'API (ex: `/users`, `/products/123`)
  - `params` (object, optionnel) - Paramètres de query string
- **Output**: Données JSON + status code
- **Exemple**:

  ```json
  {
    "endpoint": "/users",
    "params": {
      "page": 1,
      "limit": 10
    }
  }
  ```

### `api_post`

Effectue une requête POST sur l'API.

- **Input**:
  - `endpoint` (string) - Endpoint de l'API
  - `data` (object) - Données JSON à envoyer
- **Output**: Réponse + status code

### `api_put`

Effectue une requête PUT sur l'API.

- **Input**:
  - `endpoint` (string) - Endpoint de l'API
  - `data` (object) - Données JSON à mettre à jour
- **Output**: Réponse + status code

### `api_delete`

Effectue une requête DELETE sur l'API.

- **Input**:
  - `endpoint` (string) - Endpoint de l'API
- **Output**: Réponse + status code

## Configuration

### Variables d'Environnement

| Variable | Description | Défaut | Requis |
|----------|-------------|--------|--------|
| `API_BASE_URL` | URL de base de l'API | - | ✅ |
| `AUTH_TYPE` | Type d'auth (`bearer`, `api-key`, `basic`, `oauth`) | `bearer` | Non |
| `API_TOKEN` | Token d'authentification | - | ✅ |
| `ALLOWED_ENDPOINTS` | Liste des endpoints autorisés (séparés par virgules) | Tous autorisés | Non |
| `RATE_LIMIT` | Nombre de requêtes par minute | `100` | Non |
| `REQUEST_TIMEOUT` | Timeout des requêtes (secondes) | `30` | Non |

### Fichier .env

```bash
API_BASE_URL=https://api.example.com
AUTH_TYPE=bearer
API_TOKEN=your_api_token_here
ALLOWED_ENDPOINTS=/users,/products,/orders
RATE_LIMIT=100
REQUEST_TIMEOUT=30
```

## Personnalisation

### Cas d'Usage 1 : API interne d'entreprise

Vous voulez accéder à l'API interne de votre entreprise.

**Modifications nécessaires** :

1. Configurer l'URL de base :

   ```bash
   API_BASE_URL=https://internal-api.company.com
   ```

2. Si l'API utilise une API Key :

   ```bash
   AUTH_TYPE=api-key
   API_TOKEN=your_company_api_key
   ```

3. Restreindre aux endpoints nécessaires :

   ```bash
   ALLOWED_ENDPOINTS=/employees,/departments,/reports
   ```

### Cas d'Usage 2 : API publique avec rate limiting strict

Vous voulez utiliser une API publique avec des limites strictes.

**Modifications nécessaires** :

1. Réduire le rate limit :

   ```bash
   RATE_LIMIT=30  # 30 requêtes/min au lieu de 100
   ```

2. Augmenter le timeout pour les requêtes lentes :

   ```bash
   REQUEST_TIMEOUT=60  # 60 secondes
   ```

### Cas d'Usage 3 : Ajouter des headers personnalisés

Si votre API nécessite des headers spécifiques :

**Modifier** `src/server.py` :

```python
def _get_auth_headers(self) -> Dict[str, str]:
    headers = {}

    if self.auth_type == 'bearer':
        headers['Authorization'] = f'Bearer {self.token}'

    # AJOUT : Headers personnalisés
    headers['X-Company-ID'] = os.getenv('COMPANY_ID', 'default')
    headers['X-Custom-Header'] = 'custom-value'

    return headers
```

### Cas d'Usage 4 : Authentification OAuth

Pour gérer l'OAuth :

**Modifier** `src/server.py` :

```python
def _get_auth_headers(self) -> Dict[str, str]:
    headers = {}

    if self.auth_type == 'oauth':
        # Récupérer le token OAuth depuis un service
        access_token = self._get_oauth_token()
        headers['Authorization'] = f'Bearer {access_token}'

    return headers

def _get_oauth_token(self) -> str:
    """Récupère un token OAuth valide."""
    # Implémenter la logique OAuth ici
    pass
```

## Développement

### Tests locaux

```bash
# Installer les dépendances
pip install -r requirements.txt

# Définir les variables d'environnement
export API_BASE_URL=https://api.example.com
export API_TOKEN=your_token

# Lancer le serveur
python src/server.py
```

### Build Docker

```bash
docker build -t mcp-api-client .
```

### Run Docker

```bash
docker run --env-file .env mcp-api-client
```

## Sécurité

### Restrictions Actuelles

- ✅ Rate limiting actif (100 requêtes/min par défaut)
- ✅ Whitelist d'endpoints (si configurée)
- ✅ Timeout sur les requêtes (30s par défaut)
- ✅ Gestion des erreurs HTTP

### Élargir les Permissions

⚠️ **Attention** : Élargir les permissions peut créer des risques

#### Désactiver la whitelist d'endpoints

Par défaut, si `ALLOWED_ENDPOINTS` n'est pas défini, tous les endpoints sont autorisés.

Pour restreindre :

```bash
ALLOWED_ENDPOINTS=/safe-endpoint1,/safe-endpoint2
```

#### Augmenter le rate limit

```bash
RATE_LIMIT=1000  # Attention au rate limit de l'API externe !
```

#### Désactiver complètement le rate limiting

**Modifier** `src/server.py` :

```python
def _check_rate_limit(self) -> bool:
    return True  # Toujours autorisé
```

⚠️ **Risque** : Peut entraîner un blocage par l'API externe

## Troubleshooting

### Erreur : "Endpoint non autorisé"

**Solution** : Ajouter l'endpoint à `ALLOWED_ENDPOINTS`

```bash
ALLOWED_ENDPOINTS=/users,/products,/votre-nouveau-endpoint
```

### Erreur : "Rate limit atteinte"

**Solution** : Augmenter `RATE_LIMIT` ou attendre 1 minute

### Erreur : "Timeout"

**Solution** : Augmenter `REQUEST_TIMEOUT`

```bash
REQUEST_TIMEOUT=60  # 60 secondes au lieu de 30
```

### Erreur d'authentification HTTP 401

**Solution** : Vérifier `API_TOKEN` et `AUTH_TYPE`

## Intégration dans config/mcp.json

```json
{
  "mcpServers": {
    "api-client": {
      "type": "stdio",
      "command": "docker",
      "args": [
        "compose",
        "-f", ".infrastructure/docker/compose/docker-compose.dev.yml",
        "run", "mcp-api-client"
      ],
      "env": {
        "API_BASE_URL": "${input:api-base-url}",
        "API_TOKEN": "${input:api-token}"
      }
    }
  },
  "inputs": [
    {
      "type": "promptString",
      "id": "api-base-url",
      "description": "Base URL of the API"
    },
    {
      "type": "promptString",
      "id": "api-token",
      "description": "API authentication token",
      "password": true
    }
  ]
}
```

## Références

- [MCP Specification](https://modelcontextprotocol.io/)
- [httpx Documentation](https://www.python-httpx.org/)
- [Rate Limiting Best Practices](https://cloud.google.com/architecture/rate-limiting-strategies-techniques)
