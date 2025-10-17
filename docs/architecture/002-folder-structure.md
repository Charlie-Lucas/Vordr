# ADR 002 : Organisation des Dossiers

**Date** : 2025-10-17
**Statut** : Accepté
**Décideurs** : Équipe Vordr
**Lié à** : [ADR-001: Vision du Projet](./001-project-vision.md)

## Contexte

Suite à la décision que Vordr est un framework d'outillage pur (ADR-001), nous devons définir une structure de dossiers qui :

1. Sépare clairement la configuration de l'infrastructure
2. Évite toute confusion avec un projet applicatif
3. Facilite la personnalisation par l'utilisateur
4. Permet une évolution simple du framework

## Décision

### Structure Adoptée

```text
Vordr/
├── .infrastructure/        # Infrastructure & Orchestration
├── .github/                # Configuration Copilot (CŒUR)
├── .vscode/                # Configuration VS Code (CŒUR)
├── mcp-servers/            # Serveurs MCP Personnalisables
├── scripts/                # Scripts d'Automatisation
├── config/                 # Configuration Centrale
├── docs/                   # Documentation
├── tests/                  # Tests du Framework
├── Makefile                # Interface de Commandes
└── README.md
```

### Justification de Chaque Dossier

#### `.infrastructure/` - Infrastructure & Orchestration

**Rôle** : Tout ce qui concerne Docker, Kubernetes, déploiement

**Contenu** :

```text
.infrastructure/
├── docker/
│   ├── compose/              # Docker Compose par environnement
│   │   ├── docker-compose.dev.yml
│   │   ├── docker-compose.test.yml
│   │   └── docker-compose.prod.yml
│   └── base/                 # Images Docker de base
│       ├── node.Dockerfile
│       └── python.Dockerfile
├── kubernetes/               # Configs K8s (optionnel)
└── monitoring/               # Observabilité
```

**Pourquoi** :

- ✅ Isole toute la complexité infrastructure
- ✅ Permet de gérer plusieurs environnements
- ✅ Facilite l'ajout de K8s sans polluer la racine
- ✅ Clairement identifiable comme "infrastructure"

**Alternatives rejetées** :

- ❌ Laisser `docker-compose.yml` à la racine : pollue l'espace racine
- ❌ Créer un dossier `docker/` à la racine : pas assez clair sur le rôle

#### `.github/` - Configuration Copilot (CŒUR)

**Rôle** : Configuration complète de GitHub Copilot

**Contenu** :

```text
.github/
├── copilot-instructions.md   # Instructions globales
├── instructions/             # Instructions contextuelles
├── prompts/                  # Prompts réutilisables
├── chatmodes/                # Modes de chat spécialisés
└── workflows/                # CI/CD
```

**Pourquoi** :

- ✅ Standard GitHub (`.github/` est reconnu)
- ✅ Regroupe toute la configuration Copilot
- ✅ Permet versioning et collaboration
- ✅ Séparé de VS Code pour clarté

**Convention** : Tous les fichiers Copilot ont un frontmatter YAML avec métadonnées

#### `.vscode/` - Configuration VS Code (CŒUR)

**Rôle** : Configuration spécifique à VS Code

**Contenu** :

```text
.vscode/
├── settings.json       # Settings optimisés
├── extensions.json     # Extensions recommandées
├── tasks.json          # Tasks pré-configurées
├── launch.json         # Configurations debug
└── snippets/           # Code snippets
```

**Pourquoi** :

- ✅ Standard VS Code
- ✅ Partagé automatiquement avec l'équipe
- ✅ Complète la configuration Copilot

#### `mcp-servers/` - Serveurs MCP Personnalisables

**Rôle** : Serveurs Model Context Protocol starters

**Contenu** :

```text
mcp-servers/
├── database/           # Serveur pour requêtes DB
├── api-client/         # Serveur pour APIs externes
├── file-analyzer/      # Serveur pour analyse fichiers
├── _template/          # Template pour nouveaux serveurs
└── README.md           # Guide de création
```

**Pourquoi** :

- ✅ Clairement identifiable
- ✅ Facilite l'ajout de nouveaux serveurs
- ✅ `_template/` offre un point de départ
- ✅ Pas dans `.infrastructure/` car c'est du code, pas de l'infra pure

**Alternatives rejetées** :

- ❌ `src/mcp-servers/` : implique du code applicatif
- ❌ `.infrastructure/mcp-servers/` : ce n'est pas que de l'infra

#### `scripts/` - Scripts d'Automatisation

**Rôle** : Scripts bash/python pour automatiser les tâches

**Contenu** :

```text
scripts/
├── setup.sh                    # Setup initial
├── dev.sh                      # Démarrer dev
├── create-mcp-server.sh        # Créer serveur MCP
└── deploy.sh                   # Déploiement
```

**Pourquoi** :

- ✅ Standard dans les projets
- ✅ Complète le Makefile pour tâches complexes
- ✅ Facilite la maintenance et l'évolution

#### `config/` - Configuration Centrale

**Rôle** : Toute la configuration non-spécifique à un outil

**Contenu** :

```text
config/
├── env/                    # Variables d'environnement
├── mcp.json                # Config MCP
├── eslint/                 # Configs ESLint partagées
├── prettier/               # Configs Prettier
└── typescript/             # Configs TypeScript
```

**Pourquoi** :

- ✅ Centralise toute la configuration
- ✅ Facilite la découverte
- ✅ Permet réutilisation dans plusieurs projets

**Alternatives rejetées** :

- ❌ Laisser configs à la racine : trop de fichiers
- ❌ `.config/` : moins standard que `config/`

#### `docs/` - Documentation

**Rôle** : Documentation complète du framework

**Contenu** :

```text
docs/
├── architecture/           # ADR
├── guides/                 # Guides pratiques
├── reference/              # Référence API/commandes
└── CONTRIBUTING.md
```

**Pourquoi** :

- ✅ Standard dans les projets open source
- ✅ Facilite la contribution
- ✅ Sépare docs de la racine

#### `tests/` - Tests du Framework

**Rôle** : Tests du framework lui-même

**Contenu** :

```text
tests/
├── infrastructure/         # Tests Docker/infra
├── mcp-servers/            # Tests serveurs MCP
└── config/                 # Tests configuration
```

**Pourquoi** :

- ✅ Standard pour tests
- ✅ Permet CI/CD robuste
- ✅ Documente le comportement attendu

## Principes d'Organisation

### 1. Séparation des Préoccupations

Chaque dossier a une responsabilité claire et unique :

| Dossier | Responsabilité | Type |
|---------|----------------|------|
| `.infrastructure/` | Déploiement & orchestration | Infra |
| `.github/` | Configuration Copilot | Config |
| `.vscode/` | Configuration VS Code | Config |
| `mcp-servers/` | Outils MCP personnalisables | Code |
| `scripts/` | Automatisation | Scripts |
| `config/` | Configuration générale | Config |
| `docs/` | Documentation | Docs |
| `tests/` | Tests du framework | Tests |

### 2. Découvrabilité

- Noms de dossiers explicites
- README dans chaque dossier important
- Structure plate (max 2-3 niveaux)

### 3. Conventions de Nommage

- `.infrastructure/` : préfixe `.` car infrastructure de base
- `.github/`, `.vscode/` : préfixe `.` car standards des outils
- Autres dossiers : pas de préfixe, noms descriptifs
- `_template/` : préfixe `_` pour templates/meta-fichiers

### 4. Pas de Code Applicatif

- ❌ Pas de dossier `src/` : implique une application
- ❌ Pas de dossier `examples/` : implique des démos
- ❌ Pas de dossier `templates/` : implique des boilerplates
- ✅ L'utilisateur crée sa propre structure applicative

## Règles de Placement

### Infrastructure

**Dans `.infrastructure/`** :

- ✅ Docker Compose files
- ✅ Dockerfiles
- ✅ Configs Kubernetes
- ✅ Configs monitoring/observabilité
- ✅ Scripts infrastructure (backup, health-check)

**PAS dans `.infrastructure/`** :

- ❌ Code applicatif
- ❌ Serveurs MCP (c'est du code)
- ❌ Configuration d'outils (ESLint, etc.)

### Configuration

**Dans `.github/`** :

- ✅ Tout ce qui est Copilot
- ✅ Workflows CI/CD
- ✅ Templates issues/PR

**Dans `.vscode/`** :

- ✅ Settings VS Code
- ✅ Extensions
- ✅ Tasks
- ✅ Launch configs
- ✅ Snippets

**Dans `config/`** :

- ✅ Variables d'environnement
- ✅ Config MCP
- ✅ Configs outils partagées (ESLint, Prettier, etc.)

### Code

**Dans `mcp-servers/`** :

- ✅ Serveurs MCP personnalisables
- ✅ Template de serveur
- ✅ Code utilitaire pour serveurs

**Dans `scripts/`** :

- ✅ Scripts bash/python
- ✅ Automatisations
- ✅ Outils de développement

## Migration depuis Structure Actuelle

### Changements Nécessaires

```bash
# Déplacements
mcp-servers/database/ → mcp-servers/database/  # OK, déjà correct
docker-compose.yml → .infrastructure/docker/compose/docker-compose.dev.yml
tests/ → tests/  # OK, déjà correct

# Créations
mkdir -p .infrastructure/docker/{compose,base}
mkdir -p config/{env,eslint,prettier,typescript}
mkdir -p docs/{architecture,guides,reference}
mkdir -p scripts/
```

### Fichiers à Déplacer

| Fichier actuel | Nouvelle localisation | Raison |
|----------------|----------------------|--------|
| `docker-compose.yml` | `.infrastructure/docker/compose/docker-compose.dev.yml` | Spécifique à l'env dev |
| `.env.example` | `config/env/.env.example` | Configuration |
| `mcp.json` | `config/mcp.json` | Configuration |
| `.prettierrc.json` | `config/prettier/.prettierrc.json` | Config partagée |

## Conséquences

### Avantages

1. **Clarté Absolue**
   - Chaque dossier a un rôle évident
   - Impossible de confondre avec une application

2. **Scalabilité**
   - Facile d'ajouter de nouveaux composants
   - Structure supporte la croissance

3. **Maintenabilité**
   - Modifications isolées par domaine
   - Facile de trouver où modifier

4. **Collaboration**
   - Structure standard comprise par tous
   - Contribution facilitée

### Inconvénients

1. **Migration Initiale**
   - Nécessite de déplacer des fichiers existants
   - Peut casser des références dans la documentation

2. **Profondeur**
   - Certains fichiers sont plus profonds
   - Ex: `.infrastructure/docker/compose/docker-compose.dev.yml`

### Mitigations

1. **Migration Automatisée**
   - Script de migration fourni
   - Documentation claire du processus

2. **Makefile Simplificateur**
   - `make dev` abstrait la profondeur
   - Utilisateur n'a pas besoin de connaître les chemins

3. **Documentation**
   - README dans chaque dossier
   - Guide de migration détaillé

## Validation

Cette structure sera considérée comme validée si :

- ✅ Aucun code applicatif n'apparaît dans la racine ou les dossiers principaux
- ✅ Chaque dossier a un README expliquant son rôle
- ✅ La migration peut être effectuée sans casser les fonctionnalités existantes
- ✅ Les nouveaux contributeurs comprennent la structure en < 5 minutes

## Références

- [ADR-001: Vision du Projet](./001-project-vision.md)
- [Structuring Go Projects](https://github.com/golang-standards/project-layout)
- [The Twelve-Factor App](https://12factor.net/)

## Révisions

- **2025-10-17** : Version initiale - définition de la structure
