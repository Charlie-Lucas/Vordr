# Infrastructure Guide

Guide complet pour comprendre et configurer l'infrastructure Docker de Vordr.

## Architecture Overview

Vordr utilise **Docker Compose** pour orchestrer tous les services nécessaires au développement.

```text
┌─────────────────────────────────────────────────────┐
│                   VS Code + Copilot                 │
│                                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │           MCP Configuration                   │  │
│  │  (config/mcp.json)                           │  │
│  └──────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────┐
│              Docker Network (mcp-network)           │
│                                                     │
│  ┌────────────┐  ┌────────────┐  ┌──────────────┐ │
│  │ MCP GitHub │  │ MCP        │  │ MCP          │ │
│  │ Server     │  │ Database   │  │ API Client   │ │
│  │ (HTTP)     │  │ (stdio)    │  │ (stdio)      │ │
│  └────────────┘  └────────────┘  └──────────────┘ │
│                         ↓                           │
│  ┌────────────┐  ┌────────────┐  ┌──────────────┐ │
│  │ PostgreSQL │  │   Redis    │  │    ...       │ │
│  │    16      │  │     7      │  │              │ │
│  └────────────┘  └────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────┘
```

## Structure des Fichiers

```text
.infrastructure/
├── docker/
│   ├── base/                           # Images de base
│   │   ├── node.Dockerfile             # Node.js 20 Alpine
│   │   └── python.Dockerfile           # Python 3.11 Slim
│   │
│   └── compose/                        # Orchestration
│       ├── docker-compose.dev.yml      # Développement
│       ├── docker-compose.test.yml     # Tests
│       └── docker-compose.prod.yml     # Production
│
└── README.md
```

## Environnements

### Development (`dev`)

**Caractéristiques** :

- Hot reload activé
- Volumes montés pour modification en temps réel
- Logs détaillés (DEBUG)
- Tous les ports exposés pour inspection

**Démarrage** :

```bash
make dev
# ou
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml up -d
```

### Test (`test`)

**Caractéristiques** :

- Isolation complète
- Base de données temporaire
- Exécution des tests puis arrêt automatique
- Pas de volumes persistants

**Exécution** :

```bash
make test
# ou
docker compose -f .infrastructure/docker/compose/docker-compose.test.yml up --abort-on-container-exit
```

### Production (`prod`)

**Caractéristiques** :

- Images optimisées (multi-stage build)
- Pas de dev dependencies
- Healthchecks stricts
- Logs en mode INFO
- Restart automatique

**Déploiement** :

```bash
make prod-build
make prod-up
```

## Services

### MCP GitHub Server

**Type** : HTTP server (Node.js)
**Port** : 3100
**Rôle** : Proxy pour l'API GitHub avec rate limiting

**Configuration** :

```yaml
mcp-github:
  build:
    context: ../../../mcp-servers/github-server
  ports:
    - "3100:3100"
  environment:
    - GITHUB_TOKEN=${GITHUB_TOKEN}
    - PORT=3100
  healthcheck:
    test: ["CMD", "wget", "--quiet", "--tries=1", "--spider", "http://localhost:3100/health"]
```

### MCP Database Server

**Type** : stdio (Python)
**Port** : N/A (stdio)
**Rôle** : Accès sécurisé à PostgreSQL

**Configuration** :

```yaml
mcp-database:
  build:
    context: ../../../mcp-servers/database
  depends_on:
    postgres:
      condition: service_healthy
  environment:
    - POSTGRES_HOST=postgres
    - POSTGRES_DB=${POSTGRES_DB}
    - POSTGRES_USER=${POSTGRES_USER}
    - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
```

### PostgreSQL

**Version** : 16 Alpine
**Port** : 5432
**Rôle** : Base de données principale

**Configuration** :

```yaml
postgres:
  image: postgres:16-alpine
  ports:
    - "5432:5432"
  environment:
    - POSTGRES_DB=${POSTGRES_DB}
    - POSTGRES_USER=${POSTGRES_USER}
    - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
  volumes:
    - postgres_data:/var/lib/postgresql/data
  healthcheck:
    test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER}"]
    interval: 10s
    timeout: 5s
    retries: 5
```

### Redis

**Version** : 7 Alpine
**Port** : 6379
**Rôle** : Cache et sessions

**Configuration** :

```yaml
redis:
  image: redis:7-alpine
  ports:
    - "6379:6379"
  command: redis-server --requirepass ${REDIS_PASSWORD}
  volumes:
    - redis_data:/data
  healthcheck:
    test: ["CMD", "redis-cli", "--raw", "incr", "ping"]
```

## Configuration

### Variables d'Environnement

Créer un fichier `.env` à la racine :

```env
# PostgreSQL
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=vordr_db
POSTGRES_USER=vordr
POSTGRES_PASSWORD=change_me_in_production

# Redis
REDIS_HOST=redis
REDIS_PORT=6379
REDIS_PASSWORD=change_me_in_production

# MCP GitHub Server
GITHUB_TOKEN=ghp_your_token_here

# MCP API Client
API_BASE_URL=https://api.example.com
AUTH_TYPE=bearer
API_TOKEN=your_api_token
ALLOWED_ENDPOINTS=users,products,orders
RATE_LIMIT=60
REQUEST_TIMEOUT=30

# General
LOG_LEVEL=INFO
NODE_ENV=development
```

### Fichiers par Environnement

Pour des configurations spécifiques :

```bash
config/env/
├── .env.example       # Template général
├── .env.dev.example   # Développement
└── .env.prod.example  # Production
```

Copier selon l'environnement :

```bash
# Dev
cp config/env/.env.dev.example .env

# Prod
cp config/env/.env.prod.example .env
```

## Networking

### Réseau Docker

Tous les services communiquent via le réseau `mcp-network` :

```yaml
networks:
  mcp-network:
    driver: bridge
```

### Résolution DNS

Les services peuvent s'appeler par leur nom :

```python
# Dans un serveur MCP
db_host = "postgres"  # Résolu automatiquement
redis_host = "redis"
```

### Ports Exposés

**Développement** :

- PostgreSQL : `5432` (accessible depuis l'hôte)
- Redis : `6379` (accessible depuis l'hôte)
- MCP GitHub : `3100` (accessible depuis l'hôte)

**Production** :

- Pas de ports exposés (sauf proxy inverse)

## Volumes

### Volumes Persistants

```yaml
volumes:
  postgres_data:    # Données PostgreSQL
  redis_data:       # Données Redis
```

### Volumes de Développement

Monter le code source pour hot reload :

```yaml
volumes:
  - ../../../mcp-servers/database:/app
```

## Healthchecks

Chaque service critique a un healthcheck :

### PostgreSQL

```yaml
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER}"]
  interval: 10s
  timeout: 5s
  retries: 5
```

### Redis

```yaml
healthcheck:
  test: ["CMD", "redis-cli", "--raw", "incr", "ping"]
  interval: 10s
  timeout: 5s
  retries: 5
```

### MCP GitHub

```yaml
healthcheck:
  test: ["CMD", "wget", "--quiet", "--tries=1", "--spider", "http://localhost:3100/health"]
  interval: 30s
  timeout: 10s
  retries: 3
```

## Commandes Utiles

### Gestion des Services

```bash
# Démarrer tous les services
make infra-up

# Arrêter tous les services
make infra-down

# Redémarrer tous les services
make infra-restart

# Voir les logs
make infra-logs

# État des services
make infra-ps
```

### Build et Rebuild

```bash
# Build toutes les images
make infra-build

# Rebuild complet avec recréation
make infra-rebuild

# Rebuild un service spécifique
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml build mcp-database
```

### Debugging

```bash
# Logs d'un service spécifique
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml logs -f mcp-database

# Shell dans un container
docker exec -it mcp-database /bin/sh

# Inspecter le réseau
docker network inspect vordr_mcp-network

# Voir les volumes
docker volume ls
docker volume inspect vordr_postgres_data
```

### Nettoyage

```bash
# Nettoyer les fichiers temporaires
make clean

# Nettoyer les volumes Docker
make clean-docker

# Nettoyage complet
make clean-all
```

## Personnalisation

### Ajouter un Nouveau Service

#### 1. Créer le Service

**Exemple : Service de Queue (RabbitMQ)**

```yaml
# .infrastructure/docker/compose/docker-compose.dev.yml

services:
  rabbitmq:
    image: rabbitmq:3-management-alpine
    container_name: rabbitmq
    ports:
      - "5672:5672"
      - "15672:15672"  # Management UI
    environment:
      - RABBITMQ_DEFAULT_USER=${RABBITMQ_USER}
      - RABBITMQ_DEFAULT_PASS=${RABBITMQ_PASSWORD}
    volumes:
      - rabbitmq_data:/var/lib/rabbitmq
    networks:
      - mcp-network
    healthcheck:
      test: ["CMD", "rabbitmq-diagnostics", "ping"]
      interval: 30s
      timeout: 10s
      retries: 3

volumes:
  rabbitmq_data:
```

#### 2. Ajouter les Variables d'Environnement

```env
# .env
RABBITMQ_USER=vordr
RABBITMQ_PASSWORD=change_me
```

#### 3. Créer une Commande Makefile

```makefile
# Makefile

rabbitmq-start: ## Démarrer RabbitMQ
	@docker compose -f $(COMPOSE_DEV) up -d rabbitmq

rabbitmq-logs: ## Voir les logs RabbitMQ
	@docker compose -f $(COMPOSE_DEV) logs -f rabbitmq
```

### Modifier un Service Existant

#### Exemple : Ajouter pgAdmin pour PostgreSQL

```yaml
services:
  pgadmin:
    image: dpage/pgadmin4:latest
    container_name: pgadmin
    ports:
      - "5050:80"
    environment:
      - PGADMIN_DEFAULT_EMAIL=${PGADMIN_EMAIL}
      - PGADMIN_DEFAULT_PASSWORD=${PGADMIN_PASSWORD}
    volumes:
      - pgadmin_data:/var/lib/pgadmin
    networks:
      - mcp-network
    depends_on:
      - postgres

volumes:
  pgadmin_data:
```

## Optimisation Production

### Multi-Stage Build

**Exemple pour un serveur Node.js** :

```dockerfile
# .infrastructure/docker/base/node-optimized.Dockerfile

# Stage 1: Build
FROM node:20-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm ci --only=production

COPY . .
RUN npm run build

# Stage 2: Production
FROM node:20-alpine

WORKDIR /app

# Copier seulement les fichiers nécessaires
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY package*.json ./

# Sécurité
RUN addgroup -g 1000 appgroup && \
    adduser -u 1000 -G appgroup -s /bin/sh -D appuser && \
    chown -R appuser:appgroup /app

USER appuser

CMD ["node", "dist/index.js"]
```

### Secrets Management

Pour la production, utiliser Docker Secrets :

```yaml
# docker-compose.prod.yml

services:
  mcp-database:
    environment:
      - POSTGRES_PASSWORD_FILE=/run/secrets/postgres_password
    secrets:
      - postgres_password

secrets:
  postgres_password:
    file: ./secrets/postgres_password.txt
```

### Limites de Ressources

```yaml
services:
  postgres:
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G
        reservations:
          cpus: '1'
          memory: 1G
```

## Monitoring

### Logs Centralisés

Configurer un driver de logs :

```yaml
services:
  mcp-database:
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
```

### Health Status

Vérifier l'état de santé de tous les services :

```bash
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml ps

# Ou
make status
```

## Troubleshooting

### Service ne Démarre Pas

```bash
# Voir les logs complets
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml logs mcp-database

# Vérifier la configuration
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml config

# Rebuild depuis zéro
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml down -v
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml build --no-cache
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml up -d
```

### Problème de Connexion entre Services

```bash
# Vérifier le réseau
docker network inspect vordr_mcp-network

# Tester la connexion
docker exec -it mcp-database ping postgres
```

### Problème de Volumes

```bash
# Lister les volumes
docker volume ls

# Supprimer un volume spécifique
docker volume rm vordr_postgres_data

# Attention : supprime toutes les données !
```

## Ressources

- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Dockerfile Best Practices](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/)
- [Commandes Makefile](../reference/makefile-commands.md)
- [Variables d'Environnement](../reference/environment-variables.md)

## Prochaines Étapes

- [Référence des Commandes Makefile](../reference/makefile-commands.md)
- [Référence des Variables d'Environnement](../reference/environment-variables.md)
