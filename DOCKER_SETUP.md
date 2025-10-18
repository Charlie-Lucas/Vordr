# 🐳 Docker Setup for Vordr

This project uses Docker for a clean, reproducible development environment.

## Quick Start

### 1. Build the Docker images
```bash
make build-all
# or
docker compose build
```

### 2. Run tests
```bash
make test
```

### 3. Start development environment
```bash
make shell
# You're now inside the container with all dependencies installed
```

## Available Commands

Run `make help` to see all available commands:

```bash
make help
```

### Development

- `make shell` - Interactive development shell
- `make jupyter` - Start Jupyter Lab (http://localhost:8888)
- `make build-dev` - Build development image

### Testing

- `make test` - Run all tests
- `make test-unit` - Run unit tests only
- `make test-integration` - Run integration tests
- `make test-simulation` - Run physics simulation tests
- `make test-property` - Run property-based tests with Hypothesis

### Code Quality

- `make lint` - Run code linting (ruff)
- `make format` - Format code (black)
- `make check-format` - Check code formatting
- `make type-check` - Run type checking (mypy)

### Model Generation

- `make generate` - Generate all robot models
- `make validate` - Validate generated models

### Utilities

- `make clean` - Clean up containers and volumes
- `make clean-all` - Clean everything including images
- `make rebuild` - Clean and rebuild everything
- `make logs` - Show logs from all services
- `make ps` - Show running containers

## Docker Services

### dev
Development environment with source code mounted for live editing.

```bash
docker compose run --rm dev
```

### test
Testing environment with full test suite.

```bash
docker compose run --rm test
```

### generate
Model generation service.

```bash
docker compose run --rm generate
```

### jupyter
Interactive Jupyter Lab for experimentation.

```bash
docker compose up jupyter
# Access at http://localhost:8888
```

## Directory Structure

```
/home/robotics/app/    # Working directory inside container
├── src/               # Source code
├── tests/             # Test suite
├── scripts/           # Utility scripts
└── artifacts/         # Generated models (mounted volume)
```

## Environment Variables

- `PYTHONUNBUFFERED=1` - Real-time Python output
- `PYBULLET_RENDERING=DIRECT` - Headless PyBullet for testing
- `JUPYTER_ENABLE_LAB=yes` - Enable JupyterLab interface

## Volumes

- `vordr-cache` - Persistent cache for faster rebuilds
- `./artifacts` - Generated models output
- `.` - Source code (mounted in dev mode)

## CI/CD Integration

For GitHub Actions or other CI:

```bash
make ci-test
```

This generates XML coverage reports compatible with most CI systems.

## Troubleshooting

### Permission issues
The container runs as user `robotics` (UID 1000). If you have permission issues with mounted volumes:

```bash
sudo chown -R 1000:1000 artifacts/
```

### Rebuild from scratch
```bash
make clean-all
make build-all
```

### Check running containers
```bash
make ps
```

### View logs
```bash
make logs
```

## Performance Tips

1. **Use BuildKit** - Already enabled in Makefile
2. **Layer caching** - Requirements are cached separately from code
3. **Multi-stage builds** - Minimal production image size
4. **Volume mounts** - Fast development iteration

## Architecture

The Dockerfile uses a multi-stage build:

1. **builder** - Installs heavy dependencies
2. **output** - Minimal runtime image (production)
3. **development** - Adds dev tools
4. **test** - Runs test suite

This keeps the production image small while providing full dev capabilities.
