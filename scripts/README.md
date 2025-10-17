# Scripts

Scripts d'automatisation pour le framework Vordr.

## Scripts Disponibles

### `setup.sh`

Installation et configuration initiale du framework.

```bash
./scripts/setup.sh
# ou
make install
```

**Ce qu'il fait** :
- Vérifie les prérequis (Docker, Python, etc.)
- Copie `.env.example` vers `.env`
- Installe les dépendances des serveurs MCP
- Configure l'environnement de développement

### `dev.sh`

Démarre l'environnement de développement.

```bash
./scripts/dev.sh
# ou
make dev
```

**Ce qu'il fait** :
- Lance les services Docker
- Démarre les serveurs MCP
- Affiche les logs en temps réel

### `create-mcp-server.sh`

Crée un nouveau serveur MCP depuis le template.

```bash
./scripts/create-mcp-server.sh my-custom-server
# ou
make mcp-create NAME=my-custom-server
```

**Ce qu'il fait** :
- Copie le template depuis `mcp-servers/_template/`
- Remplace les placeholders avec le nom du serveur
- Crée la structure complète (src/, Dockerfile, requirements.txt, README.md)
- Ajoute une entrée dans `config/mcp.json`

### `deploy.sh`

Script de déploiement.

```bash
./scripts/deploy.sh [staging|production]
# ou
make deploy-staging
make deploy-prod
```

**Ce qu'il fait** :
- Build les images Docker
- Tag les images
- Push vers le registry
- Déploie l'environnement cible

## Utilisation

Tous les scripts peuvent être appelés :

1. **Directement** : `./scripts/script-name.sh`
2. **Via Makefile** : `make command`

Le Makefile est recommandé car il gère les dépendances et fournit une interface uniforme.

## Permissions

Si vous obtenez "Permission denied", rendez les scripts exécutables :

```bash
chmod +x scripts/*.sh
```

## Développement

### Ajouter un Nouveau Script

1. Créer `scripts/my-script.sh`
2. Ajouter le shebang : `#!/bin/bash`
3. Ajouter `set -euo pipefail` pour fail-fast
4. Rendre exécutable : `chmod +x scripts/my-script.sh`
5. Ajouter une commande dans le `Makefile`
6. Documenter ici

### Conventions

- **Fail-fast** : Utiliser `set -euo pipefail`
- **Messages colorés** : Utiliser les variables BLUE, GREEN, RED
- **Gestion d'erreurs** : Toujours vérifier les retours de commande
- **Documentation** : Commenter les sections complexes

## Références

- [Bash Best Practices](https://bertvv.github.io/cheat-sheets/Bash.html)
- [ShellCheck](https://www.shellcheck.net/) - Linter pour scripts bash
