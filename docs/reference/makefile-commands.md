# Makefile Commands Reference

Référence complète de toutes les commandes Makefile disponibles dans Vordr.

## Commandes Générales

### `make help`

Affiche l'aide avec toutes les commandes disponibles.

```bash
make help
```

### `make install`

Installation complète du projet :

- Vérifie les prérequis (Docker, Docker Compose)
- Crée le fichier `.env` depuis l'exemple
- Installe les dépendances Python des serveurs MCP (si Python disponible)

```bash
make install
```

## Développement

### `make dev`

Démarre l'environnement de développement complet.

```bash
make dev
```

**Services démarrés** :

- PostgreSQL
- Redis
- MCP GitHub Server
- MCP Database Server
- MCP API Client Server

### `make dev-logs`

Affiche les logs de l'environnement de développement en temps réel.

```bash
make dev-logs
```

**Options** : `Ctrl+C` pour arrêter l'affichage

### `make dev-stop`

Arrête l'environnement de développement.

```bash
make dev-stop
```

## MCP Servers

### `make mcp-list`

Liste tous les serveurs MCP disponibles dans le projet.

```bash
make mcp-list
# Output:
# api-client
# database
# file-analyzer
```

### `make mcp-create NAME=<name>`

Crée un nouveau serveur MCP à partir du template.

```bash
make mcp-create NAME=my-custom-server
```

**Paramètres** :

- `NAME` (requis) : Nom du nouveau serveur

**Structure créée** :

```text
mcp-servers/my-custom-server/
├── src/
│   └── server.py
├── Dockerfile
├── requirements.txt
└── README.md
```

### `make mcp-database`

Démarre uniquement le serveur MCP Database et PostgreSQL.

```bash
make mcp-database
```

### `make mcp-database-logs`

Affiche les logs du serveur MCP Database.

```bash
make mcp-database-logs
```

### `make mcp-database-rebuild`

Reconstruit et redémarre le serveur MCP Database.

```bash
make mcp-database-rebuild
```

### `make mcp-github`

Démarre uniquement le serveur MCP GitHub.

```bash
make mcp-github
```

### `make mcp-github-logs`

Affiche les logs du serveur MCP GitHub.

```bash
make mcp-github-logs
```

## Infrastructure

### `make infra-up`

Démarre tous les services Docker (équivalent à `make dev`).

```bash
make infra-up
```

### `make infra-down`

Arrête tous les services Docker.

```bash
make infra-down
```

### `make infra-restart`

Redémarre tous les services Docker avec recréation des containers.

```bash
make infra-restart
```

**Attention** : Recrée les containers (perte des données non persistées dans volumes)

### `make infra-logs`

Affiche les logs de tous les services en temps réel.

```bash
make infra-logs
```

### `make infra-ps`

Affiche l'état de tous les services Docker.

```bash
make infra-ps
```

**Output exemple** :

```text
NAME               STATUS         PORTS
mcp-database       Up 2 hours
mcp-github         Up 2 hours     0.0.0.0:3100->3100/tcp
postgres           Up 2 hours     0.0.0.0:5432->5432/tcp
redis              Up 2 hours     0.0.0.0:6379->6379/tcp
```

### `make infra-build`

Reconstruit toutes les images Docker.

```bash
make infra-build
```

**Usage** : Après modification d'un Dockerfile

### `make infra-rebuild`

Reconstruit et redémarre tous les services (build + down + up).

```bash
make infra-rebuild
```

**Usage** : Après changements majeurs d'infrastructure

## Tests

### `make test`

Exécute tous les tests (unitaires + intégration + MCP).

```bash
make test
```

**Environnement** : Utilise `docker-compose.test.yml` (isolation complète)

### `make test-unit`

Exécute uniquement les tests unitaires.

```bash
make test-unit
```

**Exclusions** : `tests/integration/`

### `make test-integration`

Exécute uniquement les tests d'intégration.

```bash
make test-integration
```

**Cible** : `tests/integration/`

### `make test-mcp`

Exécute les tests des serveurs MCP.

```bash
make test-mcp
```

**Cible** : `tests/mcp/`

### `make test-watch`

Exécute les tests en mode watch (redémarre automatiquement).

```bash
make test-watch
```

**Usage** : Développement TDD

### `make test-coverage`

Génère un rapport de couverture de code.

```bash
make test-coverage
```

**Output** :

- Console : Résumé de la couverture
- HTML : `htmlcov/index.html`

## Linting & Formatting

### `make lint`

Vérifie le code avec Markdown linting.

```bash
make lint
```

**Outils** :

- `markdownlint` pour les fichiers `.md`

### `make lint-fix`

Corrige automatiquement les problèmes de linting.

```bash
make lint-fix
```

### `make format`

Formate le code avec Prettier.

```bash
make format
```

**Fichiers concernés** :

- `*.json`
- `*.md`
- `*.yml`
- `*.yaml`

### `make format-check`

Vérifie le formatage du code (sans modification).

```bash
make format-check
```

**Usage** : CI/CD pipelines

## Nettoyage

### `make clean`

Nettoie les fichiers temporaires et caches.

```bash
make clean
```

**Fichiers supprimés** :

- `__pycache__/`
- `*.pyc`
- `.pytest_cache/`
- `htmlcov/`
- `.coverage`

### `make clean-docker`

Nettoie les volumes Docker.

```bash
make clean-docker
```

**⚠️ Attention** : Supprime toutes les données dans les volumes (PostgreSQL, Redis)

### `make clean-all`

Nettoyage complet (fichiers + Docker).

```bash
make clean-all
```

**Équivalent à** : `make clean && make clean-docker`

## Documentation

### `make docs-serve`

Démarre un serveur de documentation local (si `mkdocs` installé).

```bash
make docs-serve
```

**URL** : `http://localhost:8000`

**Installation** :

```bash
pip install mkdocs
```

### `make docs-build`

Construit la documentation statique.

```bash
make docs-build
```

**Output** : `site/`

## Production

### `make prod-build`

Construit les images pour la production.

```bash
make prod-build
```

**Fichier** : `.infrastructure/docker/compose/docker-compose.prod.yml`

### `make prod-up`

Démarre l'environnement de production.

```bash
make prod-up
```

### `make prod-down`

Arrête l'environnement de production.

```bash
make prod-down
```

### `make prod-logs`

Affiche les logs de production.

```bash
make prod-logs
```

## Utilitaires

### `make validate-config`

Valide tous les fichiers de configuration.

```bash
make validate-config
```

**Fichiers vérifiés** :

- `docker-compose.dev.yml`
- `docker-compose.test.yml`
- `docker-compose.prod.yml`
- `config/mcp.json`

### `make backup`

Crée une sauvegarde compressée du projet.

```bash
make backup
```

**Output** : `vordr-backup-YYYYMMDD-HHMMSS.tar.gz`

**Exclusions** :

- `.git/`
- `node_modules/`
- `__pycache__/`
- `.pytest_cache/`
- `htmlcov/`

### `make status`

Affiche le statut complet du projet.

```bash
make status
```

**Informations** :

- État des services Docker
- Liste des serveurs MCP
- Existence des fichiers de configuration

**Output exemple** :

```text
Project Status

Docker Services:
NAME               STATUS         PORTS
mcp-database       Up 2 hours
postgres           Up 2 hours     0.0.0.0:5432->5432/tcp
redis              Up 2 hours     0.0.0.0:6379->6379/tcp

MCP Servers:
  - api-client
  - database
  - file-analyzer

Configuration:
  ✓ .env exists
  ✓ mcp.json exists
```

## Workflows Courants

### Démarrage Quotidien

```bash
make dev          # Démarrer l'environnement
make status       # Vérifier que tout fonctionne
```

### Développement d'un Serveur MCP

```bash
make mcp-create NAME=my-server    # Créer le serveur
# ... éditer le code ...
make mcp-my-server-rebuild         # Rebuild et test
make mcp-my-server-logs            # Voir les logs
```

### Avant de Commit

```bash
make test         # Tous les tests
make lint         # Vérifier le linting
make format       # Formater le code
```

### Nettoyage Complet

```bash
make clean-all    # Tout nettoyer
make install      # Réinstaller
make dev          # Redémarrer
```

## Variables d'Environnement

Les commandes utilisent les variables définies dans `.env`.

**Fichiers Docker Compose référencés** :

- `COMPOSE_DEV` = `.infrastructure/docker/compose/docker-compose.dev.yml`
- `COMPOSE_TEST` = `.infrastructure/docker/compose/docker-compose.test.yml`
- `COMPOSE_PROD` = `.infrastructure/docker/compose/docker-compose.prod.yml`

## Personnalisation

### Ajouter une Commande

Éditer le `Makefile` :

```makefile
##@ Ma Catégorie

my-command: ## Description de ma commande
	@echo "Exécution de ma commande"
	@docker compose -f $(COMPOSE_DEV) up -d my-service
```

Utilisation :

```bash
make my-command
```

### Créer un Alias

Ajouter dans `~/.bashrc` ou `~/.zshrc` :

```bash
alias vdev='make dev'
alias vtest='make test'
alias vstatus='make status'
```

## Ressources

- [Makefile Documentation](https://www.gnu.org/software/make/manual/)
- [Infrastructure Guide](../guides/06-infrastructure.md)
- [Variables d'Environnement](./environment-variables.md)
