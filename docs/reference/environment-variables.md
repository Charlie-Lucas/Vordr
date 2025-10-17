# Environment Variables Reference

Référence complète de toutes les variables d'environnement utilisées dans Vordr.

## Configuration Générale

### `NODE_ENV`

Environnement Node.js.

- **Type** : String
- **Valeurs** : `development`, `production`, `test`
- **Défaut** : `development`
- **Utilisé par** : Services Node.js, scripts

```env
NODE_ENV=development
```

### `LOG_LEVEL`

Niveau de verbosité des logs.

- **Type** : String
- **Valeurs** : `DEBUG`, `INFO`, `WARNING`, `ERROR`
- **Défaut** : `INFO`
- **Utilisé par** : Tous les serveurs MCP, services Docker

```env
LOG_LEVEL=INFO
```

## PostgreSQL

### `POSTGRES_HOST`

Hôte du serveur PostgreSQL.

- **Type** : String
- **Défaut** : `postgres` (nom du service Docker)
- **Utilisé par** : MCP Database Server

```env
POSTGRES_HOST=postgres
```

### `POSTGRES_PORT`

Port du serveur PostgreSQL.

- **Type** : Number
- **Défaut** : `5432`
- **Utilisé par** : MCP Database Server

```env
POSTGRES_PORT=5432
```

### `POSTGRES_DB`

Nom de la base de données.

- **Type** : String
- **Défaut** : `vordr_db`
- **Utilisé par** : PostgreSQL, MCP Database Server

```env
POSTGRES_DB=vordr_db
```

### `POSTGRES_USER`

Utilisateur PostgreSQL.

- **Type** : String
- **Défaut** : `vordr`
- **Utilisé par** : PostgreSQL, MCP Database Server

```env
POSTGRES_USER=vordr
```

### `POSTGRES_PASSWORD`

**⚠️ Sensible** - Mot de passe PostgreSQL.

- **Type** : String
- **Défaut** : Aucun (doit être défini)
- **Utilisé par** : PostgreSQL, MCP Database Server
- **Sécurité** : Changer en production

```env
POSTGRES_PASSWORD=change_me_in_production
```

## Redis

### `REDIS_HOST`

Hôte du serveur Redis.

- **Type** : String
- **Défaut** : `redis` (nom du service Docker)
- **Utilisé par** : Services nécessitant du cache

```env
REDIS_HOST=redis
```

### `REDIS_PORT`

Port du serveur Redis.

- **Type** : Number
- **Défaut** : `6379`
- **Utilisé par** : Services nécessitant du cache

```env
REDIS_PORT=6379
```

### `REDIS_PASSWORD`

**⚠️ Sensible** - Mot de passe Redis.

- **Type** : String
- **Défaut** : Aucun (doit être défini)
- **Utilisé par** : Redis, services clients
- **Sécurité** : Changer en production

```env
REDIS_PASSWORD=change_me_in_production
```

## MCP GitHub Server

### `GITHUB_TOKEN`

**⚠️ Sensible** - Token d'accès GitHub (Personal Access Token).

- **Type** : String
- **Format** : `ghp_xxxxxxxxxxxx`
- **Permissions** : Selon besoins (repo, user, etc.)
- **Utilisé par** : MCP GitHub Server
- **Obtention** : [GitHub Settings > Developer settings > Personal access tokens](https://github.com/settings/tokens)

```env
GITHUB_TOKEN=ghp_your_token_here
```

### `GITHUB_API_URL`

URL de base de l'API GitHub.

- **Type** : String (URL)
- **Défaut** : `https://api.github.com`
- **Utilisé par** : MCP GitHub Server
- **Usage** : Changer pour GitHub Enterprise

```env
GITHUB_API_URL=https://api.github.com
```

## MCP API Client Server

### `API_BASE_URL`

URL de base de l'API externe à appeler.

- **Type** : String (URL)
- **Défaut** : Aucun (doit être défini)
- **Utilisé par** : MCP API Client Server
- **Exemple** : `https://api.example.com`

```env
API_BASE_URL=https://api.example.com
```

### `AUTH_TYPE`

Type d'authentification pour l'API.

- **Type** : String
- **Valeurs** : `none`, `bearer`, `basic`, `api_key`
- **Défaut** : `none`
- **Utilisé par** : MCP API Client Server

```env
AUTH_TYPE=bearer
```

### `API_TOKEN`

**⚠️ Sensible** - Token d'authentification API.

- **Type** : String
- **Défaut** : Aucun (requis si `AUTH_TYPE != none`)
- **Utilisé par** : MCP API Client Server
- **Format** : Dépend de `AUTH_TYPE`

```env
API_TOKEN=your_api_token
```

### `ALLOWED_ENDPOINTS`

Liste des endpoints autorisés (sécurité).

- **Type** : String (séparés par virgule)
- **Défaut** : Aucun (tous autorisés si non défini)
- **Utilisé par** : MCP API Client Server
- **Exemple** : `users,products,orders`

```env
ALLOWED_ENDPOINTS=users,products,orders
```

### `RATE_LIMIT`

Nombre maximum de requêtes par minute.

- **Type** : Number
- **Défaut** : `60`
- **Utilisé par** : MCP API Client Server

```env
RATE_LIMIT=60
```

### `REQUEST_TIMEOUT`

Timeout des requêtes HTTP en secondes.

- **Type** : Number
- **Défaut** : `30`
- **Utilisé par** : MCP API Client Server

```env
REQUEST_TIMEOUT=30
```

## Fichiers de Configuration

### Development (`.env`)

Fichier principal utilisé en développement local.

```env
# PostgreSQL
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=vordr_db
POSTGRES_USER=vordr
POSTGRES_PASSWORD=dev_password_123

# Redis
REDIS_HOST=redis
REDIS_PORT=6379
REDIS_PASSWORD=dev_redis_123

# MCP GitHub
GITHUB_TOKEN=ghp_your_dev_token

# MCP API Client
API_BASE_URL=https://api-dev.example.com
AUTH_TYPE=bearer
API_TOKEN=dev_api_token
ALLOWED_ENDPOINTS=users,products
RATE_LIMIT=100
REQUEST_TIMEOUT=30

# General
LOG_LEVEL=DEBUG
NODE_ENV=development
```

### Production (`.env.prod`)

Configuration optimisée pour la production.

```env
# PostgreSQL
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=vordr_prod
POSTGRES_USER=vordr_prod
POSTGRES_PASSWORD=${SECURE_POSTGRES_PASSWORD}

# Redis
REDIS_HOST=redis
REDIS_PORT=6379
REDIS_PASSWORD=${SECURE_REDIS_PASSWORD}

# MCP GitHub
GITHUB_TOKEN=${SECURE_GITHUB_TOKEN}

# MCP API Client
API_BASE_URL=https://api.example.com
AUTH_TYPE=bearer
API_TOKEN=${SECURE_API_TOKEN}
ALLOWED_ENDPOINTS=users,products,orders
RATE_LIMIT=60
REQUEST_TIMEOUT=30

# General
LOG_LEVEL=INFO
NODE_ENV=production
```

**Note** : En production, utiliser des secrets externes (Docker Secrets, Vault, etc.)

### Test (`.env.test`)

Configuration pour les tests automatisés.

```env
# PostgreSQL Test
POSTGRES_HOST=postgres-test
POSTGRES_PORT=5432
POSTGRES_DB=vordr_test
POSTGRES_USER=test_user
POSTGRES_PASSWORD=test_password

# Redis Test
REDIS_HOST=redis-test
REDIS_PORT=6379
REDIS_PASSWORD=test_redis

# MCP GitHub (mock)
GITHUB_TOKEN=test_token

# MCP API Client (mock)
API_BASE_URL=http://mock-api:3000
AUTH_TYPE=none
RATE_LIMIT=1000
REQUEST_TIMEOUT=5

# General
LOG_LEVEL=WARNING
NODE_ENV=test
```

## Validation

### Checker les Variables Manquantes

Script pour vérifier les variables requises :

```bash
#!/bin/bash

REQUIRED_VARS=(
  "POSTGRES_PASSWORD"
  "REDIS_PASSWORD"
  "GITHUB_TOKEN"
)

for var in "${REQUIRED_VARS[@]}"; do
  if [ -z "${!var}" ]; then
    echo "❌ Missing required variable: $var"
    exit 1
  fi
done

echo "✅ All required variables are set"
```

### Exemples de `.env`

Copier depuis les exemples fournis :

```bash
# Development
cp config/env/.env.dev.example .env

# Production
cp config/env/.env.prod.example .env
```

## Sécurité

### Bonnes Pratiques

1. **Ne JAMAIS commit `.env`** dans Git
   - Ajouter à `.gitignore`

2. **Utiliser des secrets managers en production**
   - Docker Secrets
   - Kubernetes Secrets
   - HashiCorp Vault
   - AWS Secrets Manager

3. **Rotation des secrets**
   - Changer régulièrement les tokens/passwords
   - Utiliser des politiques d'expiration

4. **Permissions strictes sur `.env`**

   ```bash
   chmod 600 .env
   ```

5. **Valeurs par défaut sécurisées**
   - Jamais de mots de passe en clair dans le code
   - Toujours des défauts sécurisés

### Variables Sensibles

Les variables suivantes doivent être traitées comme des **secrets** :

- `POSTGRES_PASSWORD`
- `REDIS_PASSWORD`
- `GITHUB_TOKEN`
- `API_TOKEN`

**Recommandations** :

- Utiliser `password: true` dans `mcp.json` pour les prompts
- Ne jamais logger ces valeurs
- Utiliser des tokens à portée limitée

## Docker Compose

### Injection dans Docker Compose

Les variables `.env` sont automatiquement injectées :

```yaml
services:
  postgres:
    environment:
      - POSTGRES_DB=${POSTGRES_DB}
      - POSTGRES_USER=${POSTGRES_USER}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
```

### Surcharge pour Tests

Utiliser un fichier `.env.test` :

```bash
docker compose -f docker-compose.test.yml --env-file .env.test up
```

## MCP Configuration

### Input Prompts

Définir des inputs sécurisés dans `config/mcp.json` :

```json
{
  "inputs": [
    {
      "type": "promptString",
      "id": "postgres-password",
      "password": true,
      "description": "PostgreSQL password"
    },
    {
      "type": "promptString",
      "id": "github-token",
      "password": true,
      "description": "GitHub Personal Access Token"
    }
  ]
}
```

Référencer dans les serveurs :

```json
{
  "mcpServers": {
    "mcp-database": {
      "env": {
        "POSTGRES_PASSWORD": "${input:postgres-password}"
      }
    }
  }
}
```

## Debugging

### Afficher les Variables (Dev Only)

```bash
# Lister toutes les variables
env | grep -E '^(POSTGRES|REDIS|GITHUB|API)_'

# Tester une variable spécifique
echo $POSTGRES_PASSWORD
```

**⚠️ Ne jamais faire en production !**

### Vérifier dans Docker

```bash
# Voir les variables d'un container
docker exec mcp-database env | grep POSTGRES
```

## Ressources

- [Docker Environment Variables](https://docs.docker.com/compose/environment-variables/)
- [The Twelve-Factor App - Config](https://12factor.net/config)
- [Infrastructure Guide](../guides/06-infrastructure.md)
- [MCP Servers Guide](../guides/05-mcp-servers.md)
