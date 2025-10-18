# Development Guide

**Vordr Development Workflow and Setup**

---

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Initial Setup](#initial-setup)
- [Development Workflow](#development-workflow)
- [Backend Development](#backend-development)
- [Frontend Development](#frontend-development)
- [Database Development](#database-development)
- [Testing](#testing)
- [Debugging](#debugging)
- [Common Tasks](#common-tasks)
- [Troubleshooting](#troubleshooting)

---

## Prerequisites

### Required

- **Docker** & **Docker Compose** - Container orchestration
- **Git** - Version control
- **Python 3.11+** - Backend development
- **Node.js 18+** - Frontend development (futur)

### Recommended

- **VS Code** - IDE with extensions:
  - Python
  - Docker
  - Vue - Official
  - Tailwind CSS IntelliSense
- **MongoDB Compass** - GUI for MongoDB
- **Postman** - API testing

---

## Initial Setup

### 1. Clone Repository

```bash
git clone https://github.com/Charlie-Lucas/Vordr.git
cd Vordr
```

### 2. Environment Configuration

```bash
# Copy example environment file
cp .env.example .env

# Edit with your values
nano .env
```

**Required variables**:
```env
# MongoDB
MONGO_ROOT_PASSWORD=your_secure_password
MONGO_APP_PASSWORD=another_secure_password

# Optional - Cloud backup
CLOUD_SYNC=false
CLOUD_BUCKET=s3://your-bucket
```

### 3. Start Infrastructure

```bash
# Start all services
cd .infrastructure
docker compose up -d

# Check status
docker compose ps

# View logs
docker compose logs -f
```

### 4. Verify Setup

```bash
# MongoDB should be healthy
docker compose ps mongodb

# Access Mongo Express (dev UI)
open http://localhost:8081

# Check database
docker compose exec mongodb mongosh -u admin -p ${MONGO_ROOT_PASSWORD} vordr --eval "db.stats()"
```

---

## Development Workflow

### Daily Workflow

```bash
# 1. Pull latest changes
git pull origin main

# 2. Start services
cd .infrastructure
docker compose up -d

# 3. Activate Python environment
cd ../backend-3d
source venv/bin/activate  # or venv\Scripts\activate on Windows

# 4. Install/update dependencies
pip install -r requirements.txt

# 5. Run tests
pytest tests/ -v

# 6. Start development
# ... work on code ...

# 7. Commit changes
git add .
git commit -m "feat: your feature description"
git push
```

### Branch Strategy

- `main` - Production-ready code
- `develop` - Integration branch
- `feature/*` - New features
- `bugfix/*` - Bug fixes
- `hotfix/*` - Critical production fixes

```bash
# Create feature branch
git checkout -b feature/new-model-type

# Work and commit
git add .
git commit -m "feat(modeling): add new motor mount type"

# Push and create PR
git push -u origin feature/new-model-type
```

---

## Backend Development

### Setup Python Environment

```bash
cd backend-3d

# Create virtual environment
python -m venv venv

# Activate
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Install dev dependencies
pip install pytest pytest-cov black ruff mypy
```

### Project Structure

```
backend-3d/
├── src/
│   ├── __init__.py
│   ├── modeling/           # 3D model generation
│   │   ├── motor_mount.py
│   │   ├── wheel.py
│   │   └── ...
│   ├── simulation/         # Physics simulation
│   │   └── pybullet_sim.py
│   ├── export/             # Format conversion
│   │   └── formats.py
│   └── validation/         # Model validation
│       └── validator.py
│
├── tests/                  # Test suite
│   ├── unit/              # Unit tests
│   ├── integration/       # Integration tests
│   ├── property/          # Property-based tests
│   └── conftest.py        # Pytest fixtures
│
├── requirements.txt        # Production dependencies
└── pytest.ini             # Pytest configuration
```

### Running Tests

```bash
# All tests
pytest

# Specific test file
pytest tests/unit/test_motor_mount.py

# With coverage
pytest --cov=src --cov-report=html

# Watch mode (requires pytest-watch)
ptw tests/
```

### Code Quality

```bash
# Format code
black src/ tests/

# Lint
ruff check src/ tests/

# Type check
mypy src/

# All at once
black src/ tests/ && ruff check src/ tests/ && mypy src/
```

### Creating New Models

1. **Create model file**: `src/modeling/my_model.py`

```python
from cadquery import Workplane

def create_my_model(param1: float, param2: float) -> Workplane:
    \"\"\"
    Create a new 3D model.
    
    Args:
        param1: First parameter description
        param2: Second parameter description
        
    Returns:
        CadQuery Workplane with the model
    \"\"\"
    model = (
        Workplane("XY")
        .box(param1, param2, 10)
        # ... build your model
    )
    return model
```

2. **Create tests**: `tests/unit/test_my_model.py`

```python
import pytest
from src.modeling.my_model import create_my_model

def test_my_model_creation():
    model = create_my_model(10, 20)
    assert model is not None
    # Add assertions

def test_my_model_parameters():
    with pytest.raises(ValueError):
        create_my_model(-1, 20)  # Should fail with negative
```

3. **Test locally**:

```bash
pytest tests/unit/test_my_model.py -v
```

4. **Generate artifacts**:

```bash
python scripts/generate_all_models.py
```

---

## Frontend Development

*À venir - Nuxt 3 setup*

---

## Database Development

### MongoDB Access

```bash
# MongoDB shell
docker compose exec mongodb mongosh -u admin -p PASSWORD vordr

# List collections
db.getCollectionNames()

# Query
db.models.find().limit(5)

# Count
db.models.countDocuments()
```

### Schema Management

Schemas are in `database/schemas/`:
- `models.schema.json` - 3D models
- `exports.schema.json` - Export history
- `simulations.schema.json` - Simulation results
- `users.schema.json` - User accounts (futur)

To update schema:

1. Edit JSON schema file
2. Update init script: `database/init/01-init-collections.js`
3. Restart MongoDB:

```bash
docker compose restart mongodb
```

### Seed Data

```bash
# Load sample data
docker compose exec mongodb mongosh -u admin -p PASSWORD vordr < database/init/02-seed-data.js
```

---

## Testing

### Test Types

| Type | Location | Purpose |
|------|----------|---------|
| **Unit** | `tests/unit/` | Test individual functions |
| **Integration** | `tests/integration/` | Test components together |
| **Property** | `tests/property/` | Property-based testing |
| **Simulation** | `tests/simulation/` | PyBullet tests |

### Running Tests

```bash
# Unit tests (fast)
pytest tests/unit/ -v

# Integration tests (requires Docker)
pytest tests/integration/ -v

# Property-based tests
pytest tests/property/ -v

# All tests
pytest

# With coverage
pytest --cov=src --cov-report=term-missing

# Generate HTML report
pytest --cov=src --cov-report=html
open htmlcov/index.html
```

### Writing Tests

**Unit test example**:

```python
import pytest
from src.modeling.wheel import create_wheel

def test_wheel_creation():
    wheel = create_wheel(radius=50, thickness=20)
    assert wheel is not None

def test_wheel_invalid_radius():
    with pytest.raises(ValueError, match="radius must be positive"):
        create_wheel(radius=-10, thickness=20)
```

**Integration test example**:

```python
import pytest
from src.export.formats import export_to_step
from src.modeling.wheel import create_wheel

def test_full_pipeline():
    # Generate
    wheel = create_wheel(50, 20)
    
    # Export
    path = export_to_step(wheel, "test_wheel.step")
    
    # Verify
    assert path.exists()
    assert path.stat().st_size > 0
```

---

## Debugging

### Python Debugging

**VS Code launch.json**:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: Current File",
            "type": "python",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal"
        },
        {
            "name": "Python: Pytest",
            "type": "python",
            "request": "launch",
            "module": "pytest",
            "args": ["-v", "${file}"]
        }
    ]
}
```

### Docker Debugging

```bash
# Container logs
docker compose logs -f mongodb

# Enter container
docker compose exec mongodb bash

# Inspect container
docker compose exec mongodb mongosh -u admin -p PASSWORD vordr

# Check resources
docker stats
```

### MongoDB Debugging

```bash
# Check indexes
db.models.getIndexes()

# Explain query
db.models.find({name: "wheel"}).explain("executionStats")

# Check slow queries
db.system.profile.find().sort({ts: -1}).limit(10)
```

---

## Common Tasks

### Generate New Model

```bash
# Create model file
cp src/modeling/motor_mount.py src/modeling/my_new_model.py

# Edit model
nano src/modeling/my_new_model.py

# Generate artifacts
python scripts/generate_all_models.py
```

### Backup Database

```bash
# Complete backup
./scripts/backup_complete.sh ./backups

# MongoDB only
./scripts/backup_mongodb.sh ./backups/mongodb

# View backups
ls -lh backups/
```

### Update Dependencies

```bash
# Python
pip list --outdated
pip install --upgrade package_name

# Update requirements.txt
pip freeze > requirements.txt

# Docker images
docker compose pull
docker compose up -d
```

### Clean Environment

```bash
# Remove Python cache
find . -type d -name __pycache__ -exec rm -r {} +
find . -type f -name "*.pyc" -delete

# Remove test artifacts
rm -rf .pytest_cache htmlcov .coverage

# Docker cleanup
docker compose down -v
docker system prune -a
```

---

## Troubleshooting

### MongoDB Connection Issues

```bash
# Check if running
docker compose ps mongodb

# Check logs
docker compose logs mongodb

# Restart
docker compose restart mongodb

# Verify credentials
docker compose exec mongodb mongosh -u admin -p ${MONGO_ROOT_PASSWORD}
```

### Python Import Errors

```bash
# Ensure venv activated
which python  # Should show venv path

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt

# Check PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### Docker Issues

```bash
# Rebuild images
docker compose build --no-cache

# Remove volumes
docker compose down -v

# Check disk space
df -h
docker system df
```

### Test Failures

```bash
# Run with verbose output
pytest -vv

# Show print statements
pytest -s

# Debug specific test
pytest tests/unit/test_file.py::test_function -vv -s

# Drop into debugger on failure
pytest --pdb
```

---

## Development Best Practices

### Code Style

- **Python**: Follow PEP 8, use Black formatter
- **Line length**: 120 characters
- **Imports**: Use absolute imports
- **Type hints**: Always use type hints
- **Docstrings**: Google style

### Testing

- **Coverage**: Aim for >80%
- **Test names**: Descriptive (`test_wheel_creation_with_invalid_radius`)
- **Fixtures**: Use pytest fixtures for reusable setup
- **Mocking**: Mock external dependencies

### Git Commits

- **Convention**: Follow Conventional Commits
- **Scope**: Include component (`feat(modeling):`)
- **Description**: Clear and concise
- **Body**: Explain why, not what

### Documentation

- **Code comments**: Explain why, not what
- **Docstrings**: All public functions
- **README**: Keep up to date
- **Changelog**: Document breaking changes

---

## Resources

- [CadQuery Documentation](https://cadquery.readthedocs.io/)
- [PyBullet Quickstart](https://docs.google.com/document/d/10sXEhzFRSnvFcl3XxNGhnD4N2SedqwdAvK3dsihxVUA/)
- [MongoDB Manual](https://docs.mongodb.com/manual/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pytest Documentation](https://docs.pytest.org/)

---

**Happy coding! 🚀**
