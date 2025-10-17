# ADR 001 : Vision et Philosophie du Projet Vordr

**Date** : 2025-10-17
**Statut** : Accepté
**Décideurs** : Équipe Vordr

## Contexte

GitHub Copilot et VS Code offrent de nombreuses fonctionnalités avancées de personnalisation (instructions contextuelles, prompts réutilisables, chat modes, serveurs MCP), mais leur configuration optimale nécessite une expertise et du temps. Les développeurs ont besoin d'un point de départ structuré et documenté pour exploiter ces capacités au maximum.

## Décision

**Vordr est un framework d'outillage pur**, pas une application ni une collection d'exemples.

### Philosophie

```
┌─────────────────────────────────────────────┐
│  Vordr = Configuration Framework            │
│  ≠ Application à cloner                     │
│  ≠ Boilerplate avec code applicatif        │
│  ≠ Collection d'exemples figés             │
└─────────────────────────────────────────────┘
              │
              ▼
    ┌─────────────────────┐
    │  L'utilisateur :    │
    │  1. Fork Vordr      │
    │  2. Personnalise    │
    │  3. Développe       │
    └─────────────────────┘
```

### Principes Fondamentaux

1. **Outillage avant Code**
   - Le projet fournit la configuration Copilot/VS Code optimale
   - Aucun code applicatif dans le template
   - L'utilisateur développe son application au-dessus de cet outillage

2. **Personnalisable par Design**
   - Les serveurs MCP sont des starters à modifier
   - Les instructions Copilot sont des bases à adapter
   - Chaque composant documente comment le personnaliser

3. **Infrastructure Séparée**
   - Tout ce qui est Docker/K8s dans `.infrastructure/`
   - Séparation claire entre config et infrastructure
   - Facilite la maintenance et l'évolution

4. **Documentation Comme Code**
   - Architecture Decision Records (ADR) pour toutes les décisions majeures
   - Guides pratiques pour chaque fonctionnalité
   - Chaque composant explique son rôle et son utilisation

## Objectifs

### Objectif Principal
Fournir un starter kit permettant à n'importe quel développeur de bénéficier immédiatement de la configuration Copilot/VS Code la plus avancée possible.

### Objectifs Secondaires

1. **Maximiser l'utilisation de Copilot**
   - Instructions contextuelles par langage/domaine
   - Prompts réutilisables pour tâches courantes
   - Chat modes spécialisés (Architect, Planner, Debugger)

2. **Faciliter la Personnalisation**
   - Serveurs MCP modifiables pour contexte projet
   - Structure claire et documentée
   - Scripts d'automatisation réutilisables

3. **Maintenir la Simplicité**
   - Pas de sur-engineering
   - Chaque composant a un rôle clair
   - Facile de comprendre et d'étendre

## Ce que Vordr N'EST PAS

❌ **Pas un boilerplate applicatif**
- Pas de dossier `src/` avec du code métier
- Pas d'exemple d'API ou d'application web
- L'utilisateur crée son propre `src/` ou structure applicative

❌ **Pas une collection d'exemples**
- Pas de dossier `examples/` avec des apps démo
- Pas de templates de projets spécifiques (Next.js, Express, etc.)
- Focus uniquement sur l'outillage

❌ **Pas une application**
- Pas de logique métier
- Pas de fonctionnalités à deployer
- Uniquement de la configuration et des outils

## Ce que Vordr EST

✅ **Un framework de configuration**
- Configuration Copilot optimale (`.github/`)
- Configuration VS Code optimale (`.vscode/`)
- Configuration MCP prête à personnaliser (`mcp-servers/`)

✅ **Un outil de productivité**
- Makefile pour commandes courantes
- Scripts d'automatisation
- Infrastructure Docker pré-configurée

✅ **Une base documentée**
- ADR pour comprendre les décisions
- Guides pour personnaliser
- Référence des fonctionnalités

## Cas d'Usage Typique

### Développeur créant une nouvelle API

```bash
# 1. Fork et clone Vordr
git clone https://github.com/you/vordr.git my-api-project
cd my-api-project

# 2. Setup initial
make install

# 3. Personnaliser les serveurs MCP pour son contexte
# Par exemple : adapter le serveur database pour sa BDD
nano mcp-servers/database/src/server.py

# 4. Ajouter des instructions Copilot spécifiques
nano .github/instructions/my-api.instructions.md

# 5. Démarrer l'environnement
make dev

# 6. Développer son application
mkdir src/
# Créer son code applicatif avec l'assistance Copilot optimisée
```

### Développeur rejoignant un projet existant

```bash
# 1. Clone le projet (qui utilise Vordr)
git clone https://github.com/team/project.git
cd project

# 2. Setup automatique
make install

# 3. Démarrer l'environnement
make dev

# 4. Bénéficier immédiatement de :
#    - Copilot configuré pour le projet
#    - Serveurs MCP personnalisés pour le contexte
#    - Prompts et chat modes optimisés
#    - Infrastructure Docker prête
```

## Workflow de Personnalisation

### 1. Instructions Copilot
```
.github/instructions/
├── typescript.instructions.md     # Adapter aux conventions du projet
├── python.instructions.md         # Ajouter frameworks spécifiques
└── my-domain.instructions.md      # Créer pour domaine métier
```

### 2. Serveurs MCP
```
mcp-servers/
├── database/           # Modifier pour sa BDD spécifique
├── api-client/         # Configurer pour ses APIs
└── custom-tool/        # Créer nouveaux serveurs selon besoins
```

### 3. Infrastructure
```
.infrastructure/docker/compose/
├── docker-compose.dev.yml      # Ajouter services projet
├── docker-compose.test.yml     # Configurer env de test
└── docker-compose.prod.yml     # Préparer production
```

## Conséquences

### Avantages

1. **Clarté absolue sur l'objectif du projet**
   - Pas de confusion entre template et application
   - Chaque utilisateur sait quoi faire avec Vordr

2. **Maintenance simplifiée**
   - Pas de code applicatif à maintenir
   - Focus sur l'amélioration de l'outillage

3. **Réutilisabilité maximale**
   - Fonctionne pour tout type de projet
   - Agnostique du langage/framework principal

4. **Évolution facilitée**
   - Facile d'ajouter de nouvelles instructions Copilot
   - Simple d'ajouter de nouveaux serveurs MCP starters

### Inconvénients

1. **Nécessite personnalisation initiale**
   - L'utilisateur doit adapter à son contexte
   - Pas de solution "out of the box" immédiatement productive

2. **Courbe d'apprentissage**
   - Comprendre MCP, instructions Copilot, chat modes
   - Documentation doit être excellente

### Mitigations

1. **Documentation exhaustive**
   - Guides détaillés pour chaque fonctionnalité
   - ADR expliquant chaque décision
   - README avec quickstart très clair

2. **Scripts d'automatisation**
   - Makefile pour simplifier les opérations courantes
   - Scripts de setup automatisés
   - Commandes pour créer nouveaux composants

## Références

- [GitHub Copilot Customization](https://code.visualstudio.com/docs/copilot/customization/overview)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)
- [VS Code Extension API](https://code.visualstudio.com/api)

## Révisions

- **2025-10-17** : Version initiale - définition de la vision
