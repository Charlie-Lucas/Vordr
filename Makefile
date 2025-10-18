.PHONY: help build build-dev test shell clean run generate jupyter lint format check-format docker-up docker-down docker-logs

# Enable BuildKit for better caching and multi-stage builds
export DOCKER_BUILDKIT=1
export COMPOSE_DOCKER_CLI_BUILD=1

# Colors for terminal output
COLOR_RESET=\033[0m
COLOR_BOLD=\033[1m
COLOR_GREEN=\033[32m
COLOR_YELLOW=\033[33m
COLOR_BLUE=\033[34m

help: ## Show this help message
	@echo "$(COLOR_BOLD)Vordr Robotics Modeling Pipeline$(COLOR_RESET)"
	@echo ""
	@echo "$(COLOR_GREEN)Available targets:$(COLOR_RESET)"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  $(COLOR_BLUE)%-15s$(COLOR_RESET) %s\n", $$1, $$2}'

# Docker commands (uses .infrastructure/)
docker-up: ## Start all services
	@echo "$(COLOR_GREEN)Starting services...$(COLOR_RESET)"
	cd .infrastructure && docker compose up -d

docker-down: ## Stop all services
	@echo "$(COLOR_YELLOW)Stopping services...$(COLOR_RESET)"
	cd .infrastructure && docker compose down

docker-logs: ## View logs from all services
	@echo "$(COLOR_BLUE)Showing logs...$(COLOR_RESET)"
	cd .infrastructure && docker compose logs -f

build: ## Build production Docker image
	@echo "$(COLOR_GREEN)Building production image...$(COLOR_RESET)"
	cd .infrastructure && docker compose build app

build-dev: ## Build development Docker image
	@echo "$(COLOR_GREEN)Building development image...$(COLOR_RESET)"
	cd .infrastructure && docker compose build dev

build-all: ## Build all Docker images
	@echo "$(COLOR_GREEN)Building all images...$(COLOR_RESET)"
	cd .infrastructure && docker compose build

test: ## Run all tests in Docker
	@echo "$(COLOR_GREEN)Running tests...$(COLOR_RESET)"
	cd .infrastructure && docker compose run --rm test

test-unit: ## Run unit tests only
	@echo "$(COLOR_GREEN)Running unit tests...$(COLOR_RESET)"
	docker compose run --rm test pytest tests/unit/ -v

test-integration: ## Run integration tests
	@echo "$(COLOR_GREEN)Running integration tests...$(COLOR_RESET)"
	docker compose run --rm test pytest tests/integration/ -v

test-simulation: ## Run physics simulation tests
	@echo "$(COLOR_GREEN)Running simulation tests...$(COLOR_RESET)"
	docker compose run --rm test pytest tests/simulation/ -v

test-property: ## Run property-based tests
	@echo "$(COLOR_GREEN)Running property-based tests...$(COLOR_RESET)"
	docker compose run --rm test pytest tests/property/ -v --hypothesis-show-statistics

shell: ## Start interactive development shell
	@echo "$(COLOR_GREEN)Starting development shell...$(COLOR_RESET)"
	docker compose run --rm dev

run: ## Run the application
	@echo "$(COLOR_GREEN)Running application...$(COLOR_RESET)"
	docker compose up app

generate: ## Generate robot models
	@echo "$(COLOR_GREEN)Generating robot models...$(COLOR_RESET)"
	docker compose run --rm generate

jupyter: ## Start Jupyter Lab server
	@echo "$(COLOR_GREEN)Starting Jupyter Lab...$(COLOR_RESET)"
	@echo "$(COLOR_YELLOW)Access at: http://localhost:8888$(COLOR_RESET)"
	docker compose up jupyter

lint: ## Run code linting
	@echo "$(COLOR_GREEN)Running linters...$(COLOR_RESET)"
	docker compose run --rm dev ruff check src/ tests/

format: ## Format code with black
	@echo "$(COLOR_GREEN)Formatting code...$(COLOR_RESET)"
	docker compose run --rm dev black src/ tests/

check-format: ## Check code formatting
	@echo "$(COLOR_GREEN)Checking code format...$(COLOR_RESET)"
	docker compose run --rm dev black --check src/ tests/

type-check: ## Run type checking with mypy
	@echo "$(COLOR_GREEN)Running type checks...$(COLOR_RESET)"
	docker compose run --rm dev mypy src/

clean: ## Clean up Docker containers and volumes
	@echo "$(COLOR_YELLOW)Cleaning up...$(COLOR_RESET)"
	docker compose down -v
	rm -rf artifacts/*.stl artifacts/*.urdf htmlcov/ .coverage .pytest_cache/

clean-all: clean ## Clean everything including images
	@echo "$(COLOR_YELLOW)Removing all images...$(COLOR_RESET)"
	docker compose down --rmi all -v

install-local: ## Install dependencies locally (alternative to Docker)
	@echo "$(COLOR_GREEN)Installing dependencies locally...$(COLOR_RESET)"
	python -m pip install --upgrade pip setuptools wheel
	pip install -r requirements.txt

ci-test: ## Run tests for CI/CD (with coverage report)
	@echo "$(COLOR_GREEN)Running CI tests...$(COLOR_RESET)"
	docker compose run --rm test pytest tests/ -v --cov=src --cov-report=xml --cov-report=term

validate: ## Validate generated models
	@echo "$(COLOR_GREEN)Validating models...$(COLOR_RESET)"
	docker compose run --rm app python scripts/validate_models.py artifacts/

up: ## Start all services
	docker compose up -d

down: ## Stop all services
	docker compose down

logs: ## Show logs from all services
	docker compose logs -f

ps: ## Show running containers
	docker compose ps

rebuild: clean build-all ## Clean and rebuild everything
	@echo "$(COLOR_GREEN)Rebuild complete!$(COLOR_RESET)"
