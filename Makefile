.PHONY: help install dev test clean
.DEFAULT_GOAL := help

# Configuration
COMPOSE_DEV := .infrastructure/docker/compose/docker-compose.dev.yml
COMPOSE_TEST := .infrastructure/docker/compose/docker-compose.test.yml
COMPOSE_PROD := .infrastructure/docker/compose/docker-compose.prod.yml

# Couleurs pour l'aide
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[0;33m
RESET := \033[0m

##@ Général

help: ## Afficher cette aide
	@echo "$(BLUE)Vordr Framework - Commandes Disponibles$(RESET)"
	@echo ""
	@awk 'BEGIN {FS = ":.*##"; printf "Usage: make $(GREEN)<target>$(RESET)\n"} /^[a-zA-Z_-]+:.*?##/ { printf "  $(GREEN)%-20s$(RESET) %s\n", $$1, $$2 } /^##@/ { printf "\n$(BLUE)%s$(RESET)\n", substr($$0, 5) } ' $(MAKEFILE_LIST)

install: ## Installer le projet (prérequis, dépendances, .env)
	@./scripts/setup.sh

##@ Développement

dev: ## Démarrer l'environnement de développement
	@./scripts/dev.sh dev

dev-logs: ## Afficher les logs de l'environnement de développement
	@docker compose -f $(COMPOSE_DEV) logs -f

dev-stop: ## Arrêter l'environnement de développement
	@docker compose -f $(COMPOSE_DEV) down

##@ MCP Servers

mcp-list: ## Lister les serveurs MCP disponibles
	@echo "$(BLUE)Available MCP Servers:$(RESET)"
	@ls -1 mcp-servers/ | grep -v README | grep -v _template

mcp-create: ## Créer un nouveau serveur MCP (usage: make mcp-create NAME=myserver)
	@if [ -z "$(NAME)" ]; then \
		echo "$(YELLOW)Usage: make mcp-create NAME=myserver$(RESET)"; \
		exit 1; \
	fi
	@./scripts/create-mcp-server.sh $(NAME)

mcp-database: ## Démarrer uniquement le serveur database
	@docker compose -f $(COMPOSE_DEV) up -d mcp-database postgres

mcp-database-logs: ## Voir les logs du serveur database
	@docker compose -f $(COMPOSE_DEV) logs -f mcp-database

mcp-database-rebuild: ## Reconstruire le serveur database
	@docker compose -f $(COMPOSE_DEV) build mcp-database
	@docker compose -f $(COMPOSE_DEV) up -d mcp-database

mcp-github: ## Démarrer uniquement le serveur GitHub
	@docker compose -f $(COMPOSE_DEV) up -d mcp-github

mcp-github-logs: ## Voir les logs du serveur GitHub
	@docker compose -f $(COMPOSE_DEV) logs -f mcp-github

##@ Infrastructure

infra-up: ## Démarrer tous les services (dev)
	@docker compose -f $(COMPOSE_DEV) up -d

infra-down: ## Arrêter tous les services
	@docker compose -f $(COMPOSE_DEV) down

infra-restart: ## Redémarrer tous les services
	@docker compose -f $(COMPOSE_DEV) down
	@docker compose -f $(COMPOSE_DEV) up -d --force-recreate

infra-logs: ## Afficher les logs de tous les services
	@docker compose -f $(COMPOSE_DEV) logs -f

infra-ps: ## Afficher l'état des services
	@docker compose -f $(COMPOSE_DEV) ps

infra-build: ## Reconstruire toutes les images Docker
	@docker compose -f $(COMPOSE_DEV) build

infra-rebuild: ## Reconstruire et redémarrer tous les services
	@docker compose -f $(COMPOSE_DEV) build
	@docker compose -f $(COMPOSE_DEV) down
	@docker compose -f $(COMPOSE_DEV) up -d --force-recreate

##@ Tests

test: ## Exécuter tous les tests
	@echo "$(BLUE)Running tests...$(RESET)"
	@docker compose -f $(COMPOSE_TEST) up --abort-on-container-exit
	@docker compose -f $(COMPOSE_TEST) down

test-unit: ## Exécuter les tests unitaires
	@pytest tests/ -v --ignore=tests/integration

test-integration: ## Exécuter les tests d'intégration
	@pytest tests/integration/ -v

test-mcp: ## Tester les serveurs MCP
	@pytest tests/mcp/ -v

test-watch: ## Exécuter les tests en mode watch
	@pytest tests/ --watch

test-coverage: ## Générer un rapport de couverture de code
	@pytest --cov=mcp-servers --cov-report=html --cov-report=term

##@ Linting & Formatting

lint: ## Vérifier le code (linting)
	@echo "$(BLUE)Linting code...$(RESET)"
	@markdownlint '**/*.md' --ignore node_modules || true
	@echo "$(GREEN)✓ Linting complete$(RESET)"

lint-fix: ## Corriger automatiquement les problèmes de linting
	@echo "$(BLUE)Fixing lint issues...$(RESET)"
	@markdownlint '**/*.md' --ignore node_modules --fix || true
	@echo "$(GREEN)✓ Linting fixes applied$(RESET)"

format: ## Formater le code (Prettier)
	@echo "$(BLUE)Formatting code...$(RESET)"
	@prettier --write '**/*.{json,md,yml,yaml}' --ignore-path config/prettier/.prettierignore
	@echo "$(GREEN)✓ Formatting complete$(RESET)"

format-check: ## Vérifier le formatage du code
	@prettier --check '**/*.{json,md,yml,yaml}' --ignore-path config/prettier/.prettierignore

##@ Nettoyage

clean: ## Nettoyer les fichiers temporaires et caches
	@echo "$(BLUE)Cleaning temporary files...$(RESET)"
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete 2>/dev/null || true
	@find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	@find . -type d -name "htmlcov" -exec rm -rf {} + 2>/dev/null || true
	@rm -rf .coverage 2>/dev/null || true
	@echo "$(GREEN)✓ Cleanup complete$(RESET)"

clean-docker: ## Nettoyer les volumes Docker
	@echo "$(YELLOW)⚠️  This will remove all Docker volumes$(RESET)"
	@docker compose -f $(COMPOSE_DEV) down -v

clean-all: clean clean-docker ## Nettoyage complet (fichiers + Docker)

##@ Documentation

docs-serve: ## Démarrer un serveur pour la documentation (si mkdocs disponible)
	@if command -v mkdocs &> /dev/null; then \
		mkdocs serve; \
	else \
		echo "$(YELLOW)mkdocs not installed. Install with: pip install mkdocs$(RESET)"; \
	fi

docs-build: ## Construire la documentation statique
	@if command -v mkdocs &> /dev/null; then \
		mkdocs build; \
	else \
		echo "$(YELLOW)mkdocs not installed. Install with: pip install mkdocs$(RESET)"; \
	fi

##@ Production

prod-build: ## Construire pour la production
	@docker compose -f $(COMPOSE_PROD) build

prod-up: ## Démarrer l'environnement de production
	@docker compose -f $(COMPOSE_PROD) up -d

prod-down: ## Arrêter l'environnement de production
	@docker compose -f $(COMPOSE_PROD) down

prod-logs: ## Afficher les logs de production
	@docker compose -f $(COMPOSE_PROD) logs -f

##@ Utilitaires

validate-config: ## Valider les fichiers de configuration
	@echo "$(BLUE)Validating configuration files...$(RESET)"
	@docker compose -f $(COMPOSE_DEV) config > /dev/null && echo "$(GREEN)✓ Dev compose file valid$(RESET)"
	@docker compose -f $(COMPOSE_TEST) config > /dev/null && echo "$(GREEN)✓ Test compose file valid$(RESET)"
	@docker compose -f $(COMPOSE_PROD) config > /dev/null && echo "$(GREEN)✓ Prod compose file valid$(RESET)"
	@python -m json.tool config/mcp.json > /dev/null && echo "$(GREEN)✓ mcp.json valid$(RESET)"

backup: ## Créer une sauvegarde du projet
	@echo "$(BLUE)Creating backup...$(RESET)"
	@tar -czf vordr-backup-$$(date +%Y%m%d-%H%M%S).tar.gz \
		--exclude='.git' \
		--exclude='node_modules' \
		--exclude='__pycache__' \
		--exclude='.pytest_cache' \
		--exclude='htmlcov' \
		.
	@echo "$(GREEN)✓ Backup created$(RESET)"

status: ## Afficher le statut du projet
	@echo "$(BLUE)Project Status$(RESET)"
	@echo ""
	@echo "$(GREEN)Docker Services:$(RESET)"
	@docker compose -f $(COMPOSE_DEV) ps 2>/dev/null || echo "  Not running"
	@echo ""
	@echo "$(GREEN)MCP Servers:$(RESET)"
	@ls -1 mcp-servers/ | grep -v README | grep -v _template | sed 's/^/  - /'
	@echo ""
	@echo "$(GREEN)Configuration:$(RESET)"
	@test -f .env && echo "  ✓ .env exists" || echo "  ✗ .env missing (run: make install)"
	@test -f config/mcp.json && echo "  ✓ mcp.json exists" || echo "  ✗ mcp.json missing"
