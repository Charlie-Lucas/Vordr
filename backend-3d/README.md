# Backend 3D - Vordr

Service de génération paramétrique de modèles 3D robotiques.

## Stack
- Python 3.12+
- CadQuery (génération 3D)
- PyBullet (simulation physique)
- FastAPI (API REST - à venir)

## Setup

```bash
cd backend-3d
pip install -r requirements.txt
```

## Tests

```bash
# Tous les tests
pytest tests/

# Tests unitaires seulement
pytest tests/unit/

# Tests avec coverage
pytest --cov=src --cov-report=html

# Tests par catégorie
pytest tests/property/    # Property-based tests
pytest tests/integration/ # Integration tests
```

## Structure

```
backend-3d/
├── src/
│   ├── modeling/      # Modèles paramétriques CadQuery
│   ├── export/        # Export formats (STL, STEP, URDF)
│   ├── validation/    # Validation géométrique
│   ├── simulation/    # PyBullet simulation (à venir)
│   └── api/          # FastAPI endpoints (à venir)
├── tests/
│   ├── unit/         # Tests unitaires
│   ├── integration/  # Tests d'intégration
│   ├── property/     # Property-based tests (Hypothesis)
│   └── simulation/   # Tests simulation physique
├── requirements.txt
├── pytest.ini
└── README.md
```

## API (à venir)

FastAPI REST API sur port 8000

Endpoints prévus :
- `POST /api/models/generate` - Générer modèle
- `GET /api/models` - Lister modèles
- `GET /api/models/{id}` - Détails modèle
- `POST /api/models/{id}/export` - Exporter (STL/STEP/URDF)
- `POST /api/models/{id}/simulate` - Simuler avec PyBullet

## Development

Voir `../.infrastructure/` pour configuration Docker.
