# Tests Vordr

Documentation complète de la stratégie de tests et de la CI/CD.

## 🎯 Stratégie de Tests

### Architecture des Tests

```
tests/
├── infrastructure/           # Tests Docker, Compose, configuration
│   └── test_docker_config.py
├── mcp/                      # Tests des serveurs MCP
│   ├── test_database_server.py
│   └── test_api_client_server.py
└── integration/              # Tests d'intégration complète
    ├── test_integration.py   (placeholder)
    └── test_stack_integration.py  (tests complets)
```

### Types de Tests

#### 1. Tests d'Infrastructure

**Fichier** : `tests/infrastructure/test_docker_config.py`

**Couvre** :
- Validation syntaxique des fichiers Docker Compose
- Vérification de la présence des services requis
- Validation de la configuration réseau
- Tests de healthchecks

**Exécution** :
```bash
pytest tests/infrastructure/ -v
```

#### 2. Tests des Serveurs MCP

**Fichiers** :
- `tests/mcp/test_database_server.py`
- `tests/mcp/test_api_client_server.py`

**Couvre** :
- Initialisation des serveurs
- Validation des schémas de tools
- Tests de sécurité (SQL injection, rate limiting)
- Gestion d'erreurs

**Exécution** :
```bash
pytest tests/mcp/ -v
```

#### 3. Tests d'Intégration

**Fichier** : `tests/integration/test_stack_integration.py`

**Couvre** :
- Connexion PostgreSQL et requêtes réelles
- Opérations Redis (cache, expiration, listes, hash)
- Interaction entre services (cache + DB)
- Tests de performance basiques
- Gestion d'erreurs réseau

**Exécution** :
```bash
# Démarrer les services d'abord
make dev

# Exécuter les tests
pytest tests/integration/ -v
```

## 🚀 GitHub Actions CI/CD

### Workflow : `.github/workflows/ci.yml`

Le workflow CI s'exécute automatiquement sur :
- Push vers `main`, `develop`, ou branches `migration/**`
- Pull Requests vers `main` ou `develop`
- Déclenchement manuel (`workflow_dispatch`)

### Jobs du Workflow

#### Job 1: Validation de Configuration
- ✅ Valide `docker-compose.*.yml`
- ✅ Valide tous les fichiers JSON
- ✅ Vérifie que les scripts sont exécutables

#### Job 2: Linting
- 📝 Lint Markdown avec `markdownlint`
- 🎨 Vérifie formatage avec Prettier

#### Job 3: Build des Images Docker
- 🐳 Build en parallèle : `mcp-database`, `mcp-api-client`
- 💾 Cache des layers Docker pour accélérer
- ⚡ Utilise Docker Buildx

#### Job 4: Tests Unitaires MCP Servers
- 🐍 Python 3.11
- ✅ pytest avec couverture de code
- 📊 Upload vers Codecov

#### Job 5: Tests Infrastructure
- 🏗️ Validation Docker Compose
- ✅ Tests de configuration

#### Job 6: Tests d'Intégration
- 🚀 Démarre la stack complète
- 🔍 Tests PostgreSQL + Redis
- ⏱️ Tests de performance
- 📋 Logs en cas d'échec

#### Job 7: Tests des Scripts
- 🐚 ShellCheck pour validation syntaxique
- ✅ Test du générateur de serveur MCP

#### Job 8: Scan de Sécurité
- 🔒 Scan Trivy des images Docker
- 🚨 Détection de vulnérabilités CRITICAL/HIGH
- 📤 Upload vers GitHub Security

#### Job 9: Validation Documentation
- 📚 Vérifie structure des docs
- 🔗 Teste tous les liens (lychee)

#### Job 10: Rapport Final
- 📊 Résumé de tous les jobs
- ✅ Statut global dans GitHub Summary

### Matrice de Tests

| Service | Build | Unit Tests | Integration | Security Scan |
|---------|-------|------------|-------------|---------------|
| mcp-database | ✅ | ✅ | ✅ | ✅ |
| mcp-api-client | ✅ | ✅ | ✅ | ✅ |
| PostgreSQL | - | - | ✅ | - |
| Redis | - | - | ✅ | - |

## 🔧 Commandes de Test

### Tests Locaux

```bash
# Tous les tests
make test

# Tests unitaires seulement
make test-unit

# Tests d'intégration (services requis)
make dev                    # Démarrer les services
make test-integration       # Exécuter les tests

# Tests MCP seulement
make test-mcp

# Tests avec couverture
make test-coverage
```

### Tests CI/CD Locaux

Simuler le workflow GitHub Actions localement :

```bash
# Installer act (https://github.com/nektos/act)
curl https://raw.githubusercontent.com/nektos/act/master/install.sh | sudo bash

# Exécuter le workflow localement
act -j validate-config
act -j build-images
act -j test-mcp-servers
```

## 📊 Couverture de Code

### Objectifs de Couverture

- **Serveurs MCP** : > 80%
- **Tests d'infrastructure** : > 70%
- **Tests d'intégration** : > 60%

### Générer le Rapport

```bash
# Générer rapport HTML
pytest --cov=mcp-servers --cov-report=html

# Ouvrir le rapport
open htmlcov/index.html
```

### CI/CD Couverture

Les rapports de couverture sont automatiquement uploadés vers **Codecov** :
- Badge de couverture dans le README
- Commentaires automatiques sur les PRs
- Historique de couverture

## 🔒 Tests de Sécurité

### Scan Trivy

Trivy scanne les images Docker pour :
- Vulnérabilités CVE (CRITICAL/HIGH)
- Secrets hardcodés
- Mauvaises configurations

**Localement** :
```bash
# Scanner une image
docker build -t mcp-database:scan mcp-servers/database
trivy image mcp-database:scan
```

### Checks de Sécurité Manuels

```bash
# Vérifier les secrets dans le code
git secrets --scan

# Vérifier les dépendances Python
pip-audit

# Scanner les scripts shell
shellcheck scripts/*.sh
```

## ✅ Checklist Avant Commit

- [ ] Tests locaux passent : `make test`
- [ ] Linting OK : `make lint`
- [ ] Formatage OK : `make format`
- [ ] Documentation à jour
- [ ] Pas de secrets dans le code
- [ ] Docker Compose valide : `make validate-config`

## 🐛 Debugging Tests

### Tests qui Échouent

```bash
# Voir les détails d'un test
pytest tests/mcp/test_database_server.py::TestDatabaseServer::test_server_initialization -v

# Mode verbose avec print
pytest tests/integration/ -v -s

# Arrêter au premier échec
pytest tests/ -x

# Voir les logs Docker
make infra-logs
```

### Tests d'Intégration qui Échouent

```bash
# Vérifier l'état des services
make infra-ps

# Voir les logs d'un service
docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml logs postgres

# Redémarrer proprement
make infra-restart
```

## 📈 Amélioration Continue

### Ajouter un Nouveau Test

1. **Créer le fichier de test** dans le bon répertoire
2. **Écrire les tests** avec pytest
3. **Exécuter localement** : `pytest nouveau_test.py -v`
4. **Commit et push** : CI s'exécute automatiquement

### Ajouter un Nouveau Service

1. **Créer le service** dans `mcp-servers/`
2. **Ajouter tests unitaires** dans `tests/mcp/`
3. **Ajouter au workflow** : Matrice de build dans `.github/workflows/ci.yml`
4. **Tests d'intégration** si nécessaire

## 🎓 Bonnes Pratiques

### Écriture de Tests

- ✅ **Noms descriptifs** : `test_database_connection_succeeds`
- ✅ **Un seul aspect par test** : Ne pas mélanger plusieurs validations
- ✅ **AAA Pattern** : Arrange, Act, Assert
- ✅ **Fixtures pytest** : Réutiliser le setup
- ✅ **Cleanup** : Toujours nettoyer après les tests

### Tests d'Intégration

- ✅ **Isolation** : Chaque test est indépendant
- ✅ **Données de test** : Utiliser des données dédiées
- ✅ **Nettoyage** : Supprimer les données créées
- ✅ **Timeouts** : Définir des timeouts raisonnables
- ✅ **Retry** : Pour les tests flaky (réseau, timing)

### CI/CD

- ✅ **Cache** : Utiliser le cache Docker/pip pour la vitesse
- ✅ **Parallélisation** : Jobs indépendants en parallèle
- ✅ **Fail Fast** : Arrêter rapidement si erreur critique
- ✅ **Logs** : Toujours afficher les logs en cas d'échec
- ✅ **Notifications** : Alertes sur échecs

## 🔗 Ressources

- [pytest Documentation](https://docs.pytest.org/)
- [GitHub Actions Docs](https://docs.github.com/actions)
- [Docker Testing Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Trivy Documentation](https://aquasecurity.github.io/trivy/)
- [Codecov Documentation](https://docs.codecov.com/)

## 📞 Support

Pour toute question sur les tests :
1. Consulter cette documentation
2. Voir les exemples dans `tests/`
3. Consulter les logs du workflow GitHub Actions
4. Ouvrir une issue avec le tag `testing`
