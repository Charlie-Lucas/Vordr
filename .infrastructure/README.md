# Infrastructure - Vordr

Configuration Docker, docker-compose et CI/CD pour le projet Vordr.

## Services

### backend-3d
API Python pour génération de modèles 3D.

- **Port** : 8000
- **Image** : Dockerfile.backend
- **Volumes** :
  - `../backend-3d/src:/app/src` - Code source
  - `../artifacts:/app/artifacts` - Modèles générés

### frontend
Interface utilisateur Nuxt/Vite (à configurer).

- **Port** : 3000
- **Image** : Dockerfile.frontend (à créer)
- **Volumes** :
  - `../frontend/src:/app/src` - Code source

### mongodb
Base de données pour métadonnées et historique.

- **Port** : 27017
- **Image** : mongo:7.0
- **Volumes** :
  - `mongodb_data:/data/db` - Données persistantes
  - `../database/init:/docker-entrypoint-initdb.d` - Init scripts

## Commands

### Development

```bash
# Démarrer tous les services
docker compose up -d

# Démarrer service spécifique
docker compose up -d backend-3d

# Voir les logs
docker compose logs -f

# Logs d'un service spécifique
docker compose logs -f backend-3d

# Shell dans un container
docker compose exec backend-3d bash

# Arrêter tous les services
docker compose down

# Arrêter et supprimer volumes
docker compose down -v
```

### Building

```bash
# Rebuild tous les services
docker compose build

# Rebuild service spécifique
docker compose build backend-3d

# Rebuild sans cache
docker compose build --no-cache
```

### Testing

```bash
# Run tests dans container
docker compose exec backend-3d pytest

# Run tests avec coverage
docker compose exec backend-3d pytest --cov=src
```

## Configuration Files

### Dockerfile.backend
Multi-stage build pour backend Python :
- Stage 1 : Dependencies
- Stage 2 : Development (avec tools)
- Stage 3 : Testing
- Stage 4 : Production (optimisé)

### Dockerfile.frontend (à créer)
Build Vite/Nuxt avec Node.js

### docker-compose.yml
Orchestration des services pour development

### docker-compose.prod.yml (à créer)
Configuration production avec :
- nginx reverse proxy
- Let's Encrypt SSL
- Resource limits
- Health checks

## Environment Variables

Créer `.env` à la racine :

```env
# Backend
BACKEND_PORT=8000
PYTHON_ENV=development

# Frontend
FRONTEND_PORT=3000
VITE_API_URL=http://localhost:8000

# MongoDB
MONGO_HOST=mongodb
MONGO_PORT=27017
MONGO_DB=vordr
MONGO_USER=vordr_user
MONGO_PASSWORD=change_me_in_production
```

## CI/CD

GitHub Actions workflows (à configurer) :
- `.github/workflows/backend-tests.yml` - Tests backend
- `.github/workflows/frontend-tests.yml` - Tests frontend
- `.github/workflows/docker-build.yml` - Build images
- `.github/workflows/deploy.yml` - Déploiement

## Security

- ✅ Non-root user dans containers
- ✅ Read-only filesystem où possible
- ⚠️ Authentification MongoDB à configurer
- ⚠️ Secrets via environment variables
- ⚠️ HTTPS en production (nginx + Let's Encrypt)

## Monitoring (à venir)

- Healthchecks pour tous services
- Prometheus metrics
- Grafana dashboards
- Log aggregation (ELK ou Loki)
