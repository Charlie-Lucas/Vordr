# Architecture Vordr - Multi-App Structure

**Version** : 2.0  
**Date** : October 18, 2025  
**Status** : Implémentée

---

## Vue d'Ensemble

Vordr est une plateforme de génération paramétrique de modèles 3D robotiques avec simulation physique. L'architecture est organisée en applications indépendantes avec séparation claire des responsabilités.

## Architecture Multi-App

```
Vordr/
├── backend-3d/         # Service génération 3D (Python)
├── frontend/           # Interface utilisateur (Nuxt/Vue)
├── database/           # Configuration MongoDB
├── .infrastructure/    # Docker, CI/CD
├── docs/              # Documentation
├── artifacts/         # Modèles générés
└── scripts/           # Scripts utilitaires
```

## Services

### 1. Backend 3D (Python)

**Responsabilité** : Génération paramétrique de modèles 3D robotiques.

**Stack** :
- Python 3.12+
- CadQuery (génération CAD)
- PyBullet (simulation physique)
- FastAPI (API REST)
- Motor (MongoDB async)

**Port** : 8000

**Endpoints API** :
- `POST /api/models/generate` - Générer modèle
- `GET /api/models` - Lister modèles
- `GET /api/models/{id}` - Détails modèle
- `POST /api/models/{id}/export` - Exporter (STL/STEP/URDF)
- `POST /api/models/{id}/simulate` - Simuler physique

### 2. Frontend (Nuxt 3)

**Responsabilité** : Interface utilisateur pour configuration et visualisation.

**Stack** :
- Nuxt 3
- Vue 3 (Composition API)
- TypeScript
- Three.js (visualisation 3D)
- Tailwind CSS

**Port** : 3000

**Pages** :
- `/` - Liste modèles
- `/models/new` - Créer modèle
- `/models/[id]` - Visualiser modèle 3D
- `/models/[id]/export` - Exporter modèle

### 3. MongoDB

**Responsabilité** : Stockage métadonnées et historique.

**Port** : 27017

**Collections** :
- `models` - Métadonnées modèles générés
- `exports` - Historique exports
- `simulations` - Résultats simulations
- `users` - Gestion utilisateurs (futur)

## Flux de Données

```
[Frontend] --HTTP--> [Backend API] --MongoDB Driver--> [MongoDB]
                        |
                        v
                    [CadQuery] --> [STL/STEP/URDF Files]
                        |
                        v
                    [PyBullet] --> [Simulation Results]
```

## Principes d'Architecture

### 1. Séparation des Préoccupations
- Chaque app a sa propre responsabilité
- Pas de couplage fort entre apps
- Communication via API REST

### 2. Indépendance
- Chaque app peut être développée séparément
- Tests isolés par app
- Déploiement indépendant possible

### 3. Scalabilité
- Backend peut scaler horizontalement
- Frontend servi par CDN
- MongoDB avec replica sets en production

### 4. Maintenabilité
- Structure claire et prévisible
- Documentation par app
- Standards de code cohérents

## Décisions Techniques

### Pourquoi Multi-App ?

**Avant** : Monolithe avec tout dans racine
- ❌ Difficile de savoir où ajouter code
- ❌ Tests mélangés avec source
- ❌ Docker config dispersée
- ❌ Difficile d'onboarder nouveaux devs

**Après** : Multi-app structuré
- ✅ Séparation claire frontend/backend
- ✅ Tests isolés par app
- ✅ Infrastructure centralisée
- ✅ Facile d'ajouter nouvelles apps

### Pourquoi CadQuery ?

- Langage Python (cohérent avec backend)
- API intuitive et expressive
- Export multi-formats (STL, STEP, URDF)
- Paramétrique natif

### Pourquoi PyBullet ?

- Simulation physique robuste
- Mode headless pour CI/CD
- Support URDF natif
- Gratuit et open-source

### Pourquoi FastAPI ?

- Performance élevée (async)
- Documentation OpenAPI auto-générée
- Validation Pydantic intégrée
- Écosystème Python riche

### Pourquoi Nuxt 3 ?

- Vue 3 moderne (Composition API)
- SSR/SSG out-of-the-box
- TypeScript first-class
- Écosystème Vue.js mature

## Sécurité

### Backend
- Validation Pydantic sur tous inputs
- Rate limiting par IP
- CORS configuré strictement
- Authentification JWT (à venir)

### Frontend
- CSP headers
- XSS protection
- HTTPS only en production

### Database
- Authentification MongoDB
- Encryption at rest
- Backup réguliers

## Performance

### Backend
- Async/await pour I/O
- Caching Redis (à venir)
- Connection pooling MongoDB

### Frontend
- Code splitting automatique
- Lazy loading components
- Image optimization
- Three.js optimisé

## Monitoring & Observabilité

### Logs
- Structured logging (JSON)
- Log aggregation (à configurer)

### Metrics
- Prometheus endpoints
- Grafana dashboards (à configurer)

### Tracing
- OpenTelemetry (à configurer)

## Déploiement

### Development
```bash
cd .infrastructure
docker compose up -d
```

### Production
- Backend : Container sur Cloud Run / ECS
- Frontend : Static sur Vercel / Netlify
- MongoDB : Atlas ou self-hosted replica set

## Évolution Future

### Court Terme
1. Compléter API FastAPI
2. Implémenter frontend Nuxt
3. Intégration PyBullet
4. Tests d'intégration

### Moyen Terme
1. Authentification utilisateurs
2. Collaboration temps réel
3. Bibliothèque modèles prédéfinis
4. Export Batch

### Long Terme
1. Machine learning pour optimisation
2. Multi-tenancy
3. Marketplace modèles
4. API publique

## Références

- [API Documentation](api.md)
- [Development Guide](development.md)
- [Deployment Guide](deployment.md)
- Backend: [backend-3d/README.md](../backend-3d/README.md)
- Frontend: [frontend/README.md](../frontend/README.md)
- Infrastructure: [.infrastructure/README.md](../.infrastructure/README.md)
