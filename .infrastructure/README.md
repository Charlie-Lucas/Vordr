# Infrastructure

Ce dossier contient toute l'infrastructure et l'orchestration du framework Vordr.

## Structure

```text
.infrastructure/
├── docker/              # Configuration Docker
│   ├── compose/         # Docker Compose par environnement
│   │   ├── docker-compose.dev.yml
│   │   ├── docker-compose.test.yml
│   │   └── docker-compose.prod.yml
│   └── base/            # Images Docker de base réutilisables
│       ├── node.Dockerfile
│       └── python.Dockerfile
├── kubernetes/          # Configurations Kubernetes (optionnel)
│   ├── deployments/
│   └── services/
└── monitoring/          # Configuration monitoring/observabilité
```

## Utilisation

### Docker Compose

Pour démarrer l'environnement de développement :

```bash
make dev
# ou
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml up -d
```

Pour les tests :

```bash
docker compose -f .infrastructure/docker/compose/docker-compose.test.yml up -d
```

Pour la production :

```bash
docker compose -f .infrastructure/docker/compose/docker-compose.prod.yml up -d
```

### Images Docker de Base

Les Dockerfiles dans `base/` fournissent des images réutilisables pour :

- **node.Dockerfile** : Image Node.js optimisée
- **python.Dockerfile** : Image Python optimisée

Utilisez-les dans vos propres Dockerfiles :

```dockerfile
FROM vordr-base-node:latest
# ou
FROM vordr-base-python:latest
```

## Personnalisation

1. **Ajouter des services** : Modifier les docker-compose.*.yml
2. **Créer des images custom** : Ajouter des Dockerfiles dans `base/`
3. **Configuration K8s** : Ajouter manifests dans `kubernetes/`

## Références

- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
