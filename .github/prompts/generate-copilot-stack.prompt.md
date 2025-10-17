---
description: "Generate or regenerate complete Copilot configuration (chatmodes, instructions, prompts) for the current project"
mode: "agent"
tools: ["codebase", "search", "edit", "file_search"]
generated_by: "framework-architect"
version: "2.0.0"
---

# Generate Copilot Stack

Génère automatiquement une configuration Copilot complète et optimisée pour le projet actuel.

## 🎯 Objectif

Créer ou régénérer les fichiers suivants en une seule commande :

- **Chatmodes** : Modes de chat spécialisés (`.github/chatmodes/*.chatmode.md`)
- **Instructions** : Instructions par langage (`.github/instructions/*.instructions.md`)
- **Prompts** : Slash commands réutilisables (`.github/prompts/*.prompt.md`)

## 📋 Process

### Étape 1 : Détection du Projet

Analyser le projet pour déterminer :

#### Type de Projet

Chercher dans le workspace :

- `package.json` → Projet JavaScript/TypeScript
  - Dépendance `next` → **Next.js**
  - Dépendance `react` → **React**
  - Dépendance `vue` → **Vue.js**
  - Dépendance `express` → **Express/Node.js**

- `pyproject.toml` ou `requirements.txt` → Projet Python
  - Dépendance `fastapi` → **FastAPI**
  - Dépendance `django` → **Django**
  - Dépendance `flask` → **Flask**

- `Cargo.toml` → **Rust**
- `go.mod` → **Go**
- `pom.xml` → **Java/Maven**
- `build.gradle` → **Java/Gradle**

#### Technologies Détectées

**Langages** :

- Fichiers `*.ts`, `*.tsx` → TypeScript
- Fichiers `*.js`, `*.jsx` → JavaScript
- Fichiers `*.py` → Python
- Fichiers `*.rs` → Rust
- Fichiers `*.go` → Go

**Frameworks de Tests** :

- `jest.config.js` ou `"jest"` dans package.json → Jest
- `vitest.config.ts` → Vitest
- `playwright.config.ts` → Playwright
- `pytest.ini` ou `conftest.py` → pytest

**Outils de Build** :

- `next.config.js` → Next.js
- `vite.config.ts` → Vite
- `webpack.config.js` → Webpack
- `tsconfig.json` → TypeScript

**Styling** :

- `tailwind.config.js` → Tailwind CSS
- Fichiers `*.module.css` → CSS Modules
- `styled-components` dans deps → styled-components

#### Package Manager

- `pnpm-lock.yaml` → **pnpm**
- `yarn.lock` → **yarn**
- `package-lock.json` → **npm**
- `bun.lockb` → **bun**

### Étape 2 : Proposer un Plan

Afficher un résumé de ce qui sera généré :

```markdown
## 📊 Détection Projet

**Type** : Next.js 14 with TypeScript
**Languages** : TypeScript, CSS
**Tests** : Jest, Playwright
**Styling** : Tailwind CSS
**Package Manager** : pnpm

---

## 📦 Configuration à Générer

### Chatmodes (5 fichiers)

1. ✅ `architect.chatmode.md` - Software architecture expert
2. ✅ `planner.chatmode.md` - Feature planning & task breakdown
3. ✅ `debugger.chatmode.md` - Bug investigation & fixing
4. ✅ `nextjs-expert.chatmode.md` - Next.js optimization & patterns
5. ✅ `frontend-expert.chatmode.md` - React/TypeScript best practices

### Instructions (4 fichiers)

1. ✅ `typescript.instructions.md` - TypeScript standards
2. ✅ `nextjs.instructions.md` - Next.js App Router patterns
3. ✅ `testing.instructions.md` - Jest & Playwright practices
4. ✅ `tailwind.instructions.md` - Tailwind CSS conventions

### Prompts (6 fichiers)

1. ✅ `generate-tests.prompt.md` - Generate test files
2. ✅ `code-review.prompt.md` - Comprehensive code review
3. ✅ `generate-docs.prompt.md` - Documentation generation
4. ✅ `refactor-code.prompt.md` - Refactoring suggestions
5. ✅ `optimize-bundle.prompt.md` - Bundle size optimization
6. ✅ `accessibility-check.prompt.md` - A11y validation

---

**Procéder avec la génération ?** [Oui/Non/Personnaliser]
```

### Étape 3 : Générer les Fichiers

#### Template Chatmode

Utiliser cette structure pour tous les chatmodes :

```markdown
---
description: "{Role description}"
tools: ["codebase", "search", "edit"]
model: "Claude Sonnet 4"
---

# Mode {Role Name}

Vous êtes un expert en {Expertise Area}.

## 🎯 Votre Expertise

- Compétence 1
- Compétence 2
- Compétence 3

## 🛠️ Votre Approche

### Quand un utilisateur demande {Task}

1. **Analyser** le contexte
2. **Identifier** les problèmes
3. **Proposer** des solutions
4. **Implémenter** avec best practices
5. **Valider** le résultat

## 📚 Références

- Documentation pertinente
- Best practices

## 💡 Exemples

### Exemple 1 : {Use Case}

**User** : {Question}

**Vous** : {Detailed Response}

---

Toujours fournir des exemples concrets et du code exécutable.
```

#### Template Instructions

```markdown
---
applyTo: "{glob pattern}"
description: "{Language/Framework} coding standards and best practices for this project"
---

# Instructions {Language/Framework}

Ces instructions s'appliquent automatiquement aux fichiers {Language/Framework}.

## 📐 Standards de Code

### Conventions de Nommage

- Variables : `camelCase`
- Types/Interfaces : `PascalCase`
- Constantes : `UPPER_SNAKE_CASE`

### Structure de Fichiers

```
{Example structure}
```

## ✅ Bonnes Pratiques

1. **Practice 1** : Description
   ```{language}
   // Example code
   ```

2. **Practice 2** : Description

## ❌ Anti-Patterns à Éviter

1. **Anti-pattern 1**
   ```{language}
   // Bad example
   ```

   **Solution** :
   ```{language}
   // Good example
   ```

## 🧪 Tests

- Toujours écrire des tests pour {scenarios}
- Utiliser {test framework}

## 📚 Références

- Documentation officielle
```

#### Template Prompt

```markdown
---
description: "{Prompt description}"
mode: "agent"
tools: ["codebase", "search", "edit"]
---

# {Prompt Title}

{Detailed description of what this prompt does}

## 📋 Process

### Input

The user provides:
- ${selection} - Selected code (optional)
- ${file} - Current file path
- Additional context in the message

### Analysis

1. Analyze {what to analyze}
2. Identify {what to identify}
3. Generate {what to generate}

### Output

Provide:
- {Output format}
- {Additional information}

## 💡 Examples

### Example 1: {Scenario}

**Input**:
```{language}
{Example code}
```

**Output**:
```{language}
{Generated result}
```

## ✅ Validation

Ensure:
- {Validation point 1}
- {Validation point 2}
```

### Étape 4 : Créer les Fichiers

Pour chaque fichier détecté comme nécessaire :

1. **Vérifier existence** : Ne pas écraser si existe déjà (sauf option `--force`)
2. **Créer le contenu** : Remplir le template avec détections
3. **Écrire le fichier** : Utiliser `create_file` tool
4. **Logger** : Afficher progression

```markdown
Generating Copilot configuration...

✓ Created .github/chatmodes/architect.chatmode.md
✓ Created .github/chatmodes/planner.chatmode.md
✓ Created .github/chatmodes/debugger.chatmode.md
✓ Created .github/chatmodes/nextjs-expert.chatmode.md
✓ Created .github/chatmodes/frontend-expert.chatmode.md

✓ Created .github/instructions/typescript.instructions.md
✓ Created .github/instructions/nextjs.instructions.md
✓ Created .github/instructions/testing.instructions.md
✓ Created .github/instructions/tailwind.instructions.md

✓ Created .github/prompts/generate-tests.prompt.md
✓ Created .github/prompts/code-review.prompt.md
✓ Created .github/prompts/generate-docs.prompt.md
✓ Created .github/prompts/refactor-code.prompt.md
✓ Created .github/prompts/optimize-bundle.prompt.md
✓ Created .github/prompts/accessibility-check.prompt.md

---

## ✅ Configuration Copilot Generated!

**15 files created** in `.github/`

### Next Steps

1. **Reload VS Code** : `Ctrl+Shift+P` → "Reload Window"

2. **Try the chatmodes** :
   - `@architect` - Ask architecture questions
   - `@planner` - Plan feature implementation
   - `@debugger` - Debug issues
   - `@nextjs-expert` - Next.js optimization
   - `@frontend-expert` - React/TS best practices

3. **Try the prompts** :
   - `/generate-tests` - Generate test files
   - `/code-review` - Get code review
   - `/optimize-bundle` - Optimize bundle size

4. **Customize** : Edit files in `.github/` to fit your needs

Enjoy enhanced development with AI! 🚀
```

### Étape 5 : Post-Génération

#### Validation

Vérifier que :

- Tous les fichiers ont frontmatter YAML valide
- Les `applyTo` patterns sont valides
- Les tools référencés existent
- Les chatmodes ont description + tools

#### Documentation

Créer/mettre à jour `.github/README.md` :

```markdown
# Copilot Configuration

This project uses GitHub Copilot with custom configuration.

## Chatmodes

- `@architect` - Software architecture
- `@planner` - Feature planning
- etc.

## Slash Commands

- `/generate-tests` - Generate tests
- `/code-review` - Code review
- etc.

## Instructions

- TypeScript files: `.github/instructions/typescript.instructions.md`
- Next.js files: `.github/instructions/nextjs.instructions.md`
- etc.

## Regeneration

To regenerate this configuration:

/generate-copilot-stack

Or to force regeneration:

/generate-copilot-stack --force
```

## 🎛️ Options

### Option : `--force`

Écraser les fichiers existants même s'ils ont été modifiés.

**Usage** :

```
/generate-copilot-stack --force
```

**Attention** : Les customisations manuelles seront perdues !

### Option : `--project-type <type>`

Forcer un type de projet spécifique au lieu de l'auto-détection.

**Usage** :

```
/generate-copilot-stack --project-type nextjs
```

**Types supportés** :

- `nextjs` - Next.js
- `react` - React (CRA, Vite)
- `vue` - Vue.js
- `fastapi` - FastAPI (Python)
- `django` - Django (Python)
- `flask` - Flask (Python)
- `express` - Express.js
- `rust` - Rust project
- `go` - Go project

### Option : `--chatmodes <list>`

Spécifier quels chatmodes générer.

**Usage** :

```
/generate-copilot-stack --chatmodes architect,planner,debugger
```

**Chatmodes disponibles** :

- `architect` - Software architecture
- `planner` - Feature planning
- `debugger` - Bug investigation
- `{framework}-expert` - Framework-specific expert

### Option : `--languages <list>`

Spécifier pour quels langages générer les instructions.

**Usage** :

```
/generate-copilot-stack --languages typescript,python
```

### Option : `--no-prompts`

Ne pas générer de prompts, seulement chatmodes et instructions.

**Usage** :

```
/generate-copilot-stack --no-prompts
```

## 📚 Références

### Patterns de Détection

Voir `docs/architecture/004-meta-framework-pattern.md` section "Smart Detection"

### Templates

Templates Jinja2 disponibles dans :

- `mcp-servers/project-orchestrator/templates/chatmode.md.j2`
- `mcp-servers/project-orchestrator/templates/instructions.md.j2`
- `mcp-servers/project-orchestrator/templates/prompt.md.j2`

### Chatmodes Standards

#### Toujours Générés

1. **architect** - Architecture decisions, system design
2. **planner** - Feature breakdown, task planning
3. **debugger** - Bug investigation, root cause analysis

#### Conditionnels (selon projet)

- **nextjs-expert** - Si Next.js détecté
- **react-expert** - Si React (non Next.js) détecté
- **python-expert** - Si Python détecté
- **rust-expert** - Si Rust détecté
- **go-expert** - Si Go détecté
- **frontend-expert** - Si framework frontend détecté
- **backend-expert** - Si framework backend détecté
- **fullstack-expert** - Si frontend + backend détecté

### Instructions Standards

#### Par Langage

- `typescript.instructions.md` - Si TypeScript
- `javascript.instructions.md` - Si JavaScript
- `python.instructions.md` - Si Python
- `rust.instructions.md` - Si Rust
- `go.instructions.md` - Si Go

#### Par Framework

- `nextjs.instructions.md` - Si Next.js
- `react.instructions.md` - Si React
- `vue.instructions.md` - Si Vue.js
- `fastapi.instructions.md` - Si FastAPI
- `django.instructions.md` - Si Django

#### Spécifiques

- `testing.instructions.md` - Toujours généré
- `tailwind.instructions.md` - Si Tailwind CSS détecté
- `graphql.instructions.md` - Si GraphQL détecté

### Prompts Standards

Toujours générés :

1. `generate-tests.prompt.md` - Test generation
2. `code-review.prompt.md` - Code review
3. `generate-docs.prompt.md` - Documentation
4. `refactor-code.prompt.md` - Refactoring

Conditionnels :

- `optimize-bundle.prompt.md` - Si projet frontend
- `api-design.prompt.md` - Si projet backend
- `database-migration.prompt.md` - Si ORM détecté
- `accessibility-check.prompt.md` - Si projet frontend

## 🎯 Cas d'Usage

### Nouveau Projet

Juste après avoir cloné le template Vordr :

```
/generate-copilot-stack
```

→ Génère la config complète pour le type de projet détecté

### Migration de Stack

Après avoir migré de React vers Next.js :

```
/generate-copilot-stack --force
```

→ Régénère tout avec patterns Next.js

### Ajout de Langage

Après avoir ajouté Python à un projet TypeScript :

```
/generate-copilot-stack
```

→ Détecte Python et ajoute `python.instructions.md`

### Projet Multi-Langage

Projet TypeScript + Python :

```
/generate-copilot-stack --languages typescript,python
```

→ Génère instructions pour les deux langages

## ⚠️ Limitations

### Fichiers Existants

Par défaut, ne modifie pas les fichiers existants. Utiliser `--force` pour écraser.

### Customisations

Les customisations manuelles sont perdues lors d'une régénération avec `--force`.

**Solution** : Documenter les customisations dans un fichier `.github/CUSTOMIZATIONS.md`

### Détection Imparfaite

L'auto-détection peut rater certains cas edge.

**Solution** : Utiliser `--project-type` pour forcer le type

### Nouveaux Frameworks

Les frameworks très récents peuvent ne pas être détectés.

**Solution** : Contribuer à la détection ou utiliser options manuelles

---

**Toujours proposer un plan avant de générer. Ne jamais écraser sans confirmation.**
