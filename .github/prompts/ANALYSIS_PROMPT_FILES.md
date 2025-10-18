# Analyse VS Code Prompt Files pour Framework Multi-Agent

**Date**: 17 octobre 2025  
**Auteur**: META Expert (via workflow multi-agent)  
**Contexte**: Intégration des Prompt Files VS Code dans notre framework multi-agent Vordr

---

## 📋 Vue d'ensemble

Les **Prompt Files** sont des fichiers Markdown (`.prompt.md`) qui définissent des prompts réutilisables pour des tâches de développement courantes. Ils permettent de créer une **bibliothèque standardisée de workflows** déclenchables à la demande dans VS Code.

### Différence clé: Prompt Files vs Custom Instructions vs Chat Modes

| Aspect | Custom Instructions | Chat Modes | Prompt Files |
|--------|---------------------|------------|--------------|
| **Portée** | Appliqué à toutes les requêtes | Configure l'environnement de chat | Tâche spécifique on-demand |
| **Déclenchement** | Automatique | Sélection manuelle du mode | `/nom-du-prompt` ou commande |
| **Cas d'usage** | Règles globales du projet | Expertise spécialisée | Workflow réutilisable |
| **Notre usage actuel** | `.instructions.md` | `.chatmode.md` | **À implémenter** |

---

## 🏗️ Format des Prompt Files

### Structure de base

```markdown
---
description: "Description courte du prompt"
mode: "agent"  # ask | edit | agent (défaut)
model: "Claude Sonnet 4"  # Optionnel
tools: ['edit', 'search', 'runCommands', 'archon/*']
---

# Instructions du prompt

Contenu Markdown avec:
- Instructions détaillées
- Références à d'autres fichiers: [instructions](../../instructions/file.md)
- Variables: ${workspaceFolder}, ${selection}, ${input:variableName}
- Liens vers autres prompts ou fichiers workspace
```

### Métadonnées YAML (Front Matter)

| Champ | Description | Valeurs |
|-------|-------------|---------|
| `description` | Description courte (affichée dans l'UI) | String |
| `mode` | Mode de chat utilisé | `ask`, `edit`, `agent` |
| `model` | Modèle IA spécifique | "Claude Sonnet 4", etc. |
| `tools` | Liste des outils disponibles | Array de noms d'outils |

### Variables supportées

```markdown
# Variables workspace
${workspaceFolder}
${workspaceFolderBasename}

# Variables de sélection
${selection}
${selectedText}

# Variables de fichier
${file}
${fileBasename}
${fileDirname}
${fileBasenameNoExtension}

# Variables d'input (paramètres passés par l'utilisateur)
${input:variableName}
${input:variableName:placeholder}
```

---

## 🎯 Priorité des outils (Tool List Priority)

**Ordre de priorité** lors de l'exécution d'un prompt:

1. **Outils spécifiés dans le Prompt File** (si définis)
2. **Outils du Chat Mode référencé** (si `mode` spécifié)
3. **Outils par défaut du mode sélectionné**

Cela permet une **composition flexible** : un prompt peut surcharger les outils d'un chatmode.

---

## 📁 Localisation des fichiers

### Workspace Prompt Files
- **Emplacement par défaut**: `.github/prompts/`
- **Configuration**: `chat.promptFilesLocations` (multi-dossiers possible)
- **Portée**: Disponible uniquement dans ce workspace
- **Usage**: Prompts spécifiques au projet

### User Prompt Files
- **Emplacement**: Dossier de profil VS Code courant
- **Portée**: Disponible dans tous les workspaces
- **Sync**: Via Settings Sync VS Code
- **Usage**: Prompts personnels réutilisables

---

## 🚀 Utilisation des Prompt Files

### Activation
1. Activer le setting: `chat.promptFiles`
2. Créer un prompt: Chat view → Configure Chat → Prompt Files → New

### Exécution

**Option 1: Via Chat Input** (recommandé)
```
/create-react-form
/create-react-form: formName=MyForm, fields=name,email
```

**Option 2: Via Command Palette**
- `Chat: Run Prompt` → Sélection du prompt

**Option 3: Play Button dans l'éditeur**
- Ouvrir le `.prompt.md` → Cliquer le bouton Play
- Choisir: session actuelle ou nouvelle session

---

## 💡 Capacités clés pour notre framework

### 1. **Composition hiérarchique**

Les prompt files peuvent **référencer d'autres prompts** et **instructions files**:

```markdown
# Mon prompt avancé

[Instructions générales](../../instructions/archon-workflow.instructions.md)
[Setup initial](./setup-environment.prompt.md)
[Validation](./validate-output.prompt.md)

Maintenant, applique ces trois étapes à ${input:taskName}.
```

### 2. **Intégration avec Archon MCP**

```markdown
---
tools: ['archon/*', 'edit', 'search', 'runCommands']
---

# Workflow task executor

1. Récupérer la tâche actuelle: `find_tasks(status="doing")`
2. Analyser les requirements
3. Exécuter selon le chatmode suggéré
4. Mettre à jour le statut: `manage_task("update", ...)`
```

### 3. **Paramètres d'entrée dynamiques**

```markdown
# Générer un modèle 3D

Créer un modèle CadQuery pour: ${input:componentName}

Dimensions:
- Largeur: ${input:width:50}mm
- Hauteur: ${input:height:30}mm

Export en: ${input:formats:STEP,STL,URDF}
```

### 4. **Référencement de contexte**

```markdown
# Code review avec contexte

Analyser le fichier: [${fileBasename}](${file})

Workspace: ${workspaceFolder}

Sélection actuelle:
\`\`\`
${selection}
\`\`\`

Appliquer les standards du projet: [coding standards](../../instructions/coding-standards.instructions.md)
```

---

## 🔗 Interaction avec nos Chat Modes existants

### Scénario d'intégration

**Chat Modes** (`.chatmode.md`):
- Définissent une **expertise spécialisée** (3D modeling, robotics, testing, etc.)
- Configuration d'outils et modèle
- Instructions générales du domaine

**Prompt Files** (`.prompt.md`):
- **Workflows spécifiques** utilisant un chatmode
- Tâches réutilisables (ex: "créer un bracket SG90", "setup test suite")
- Paramètres d'entrée variables

**Exemple de composition**:

```markdown
# .github/prompts/create-servo-bracket.prompt.md
---
description: "Créer un servo bracket avec tests complets"
mode: "3d-modeling-expert"  # Référence notre chatmode custom
tools: ['modeling_3d', 'archon/*']
---

# Workflow: Servo Bracket Complet

Utilise l'expertise 3D modeling pour créer un servo bracket:

1. **Design**: Bracket pour ${input:servoModel:SG90}
2. **Validation**: Tests géométriques
3. **Export**: Formats ${input:formats:STEP,STL,URDF}
4. **Documentation**: Mise à jour dans Archon

[Instructions 3D](../../instructions/3d-modeling.instructions.md)
```

---

## 📊 Patterns d'utilisation recommandés

### Pattern 1: Task Executor Prompts

**Un prompt par type de tâche récurrente**:
- `/execute-modeling-task` → Lit une tâche Archon, exécute le workflow 3D
- `/execute-testing-task` → Workflow de tests avec validation
- `/execute-documentation-task` → Mise à jour cohérente de docs

### Pattern 2: Multi-Step Workflow Prompts

**Prompts composites référençant d'autres prompts**:
```markdown
# /full-feature-implementation
[Setup environment](./setup-env.prompt.md)
[Design component](./design-3d.prompt.md)
[Create tests](./create-tests.prompt.md)
[Update docs](./update-docs.prompt.md)
```

### Pattern 3: Parameterized Component Generators

**Prompts pour génération répétitive**:
```markdown
# /create-robot-component
Component: ${input:type:bracket|wheel|mount}
Specs: ${input:specs}
Target servo: ${input:servo:SG90}
```

### Pattern 4: Context-Aware Code Review

**Prompts avec sélection et fichier courant**:
```markdown
# /review-with-standards
Fichier: ${file}
Code sélectionné: ${selection}
Standards: [project standards](../../instructions/coding-standards.md)
```

---

## 🎨 Architecture d'intégration proposée

### Structure de répertoires

```
.github/
├── chatmodes/               # Nos chatmodes existants
│   ├── 3d-modeling-expert.chatmode.md
│   ├── robotics-expert.chatmode.md
│   ├── testing-simulation-expert.chatmode.md
│   ├── meta-expert.chatmode.md
│   ├── project-manager.chatmode.md
│   ├── documentation-expert.chatmode.md  # Nouveau
│   └── git-expert.chatmode.md            # Nouveau
│
├── prompts/                 # Nos prompt files (NOUVEAU)
│   ├── workflows/           # Workflows complets
│   │   ├── execute-modeling-task.prompt.md
│   │   ├── execute-testing-task.prompt.md
│   │   ├── execute-robotics-task.prompt.md
│   │   └── full-feature-workflow.prompt.md
│   │
│   ├── generators/          # Générateurs paramétrés
│   │   ├── create-servo-bracket.prompt.md
│   │   ├── create-wheel.prompt.md
│   │   ├── create-motor-mount.prompt.md
│   │   └── create-test-suite.prompt.md
│   │
│   ├── reviews/             # Code review & validation
│   │   ├── review-3d-model.prompt.md
│   │   ├── review-tests.prompt.md
│   │   └── validate-export.prompt.md
│   │
│   └── archon/              # Intégration Archon
│       ├── start-task.prompt.md
│       ├── complete-task.prompt.md
│       └── update-documentation.prompt.md
│
└── instructions/            # Nos instructions existantes
    ├── archon-workflow.instructions.md
    └── archon-workflow-integration.instructions.md
```

### Mapping Chatmodes → Prompt Files

| Chatmode | Prompt Files associés |
|----------|-----------------------|
| `3d-modeling-expert` | `create-servo-bracket`, `create-wheel`, `review-3d-model` |
| `testing-simulation-expert` | `create-test-suite`, `review-tests`, `validate-export` |
| `robotics-expert` | `execute-robotics-task`, `simulate-assembly` |
| `documentation-expert` | `update-documentation`, `create-readme` |
| `git-expert` | `create-pr`, `review-commits` |
| `project-manager` | `start-task`, `complete-task`, `full-feature-workflow` |

---

## ✅ Meilleures pratiques VS Code

D'après la documentation officielle:

1. **Description claire** : Décrire précisément ce que fait le prompt et le format de sortie attendu
2. **Exemples input/output** : Fournir des exemples pour guider l'IA
3. **Références Markdown** : Utiliser des liens vers instructions plutôt que dupliquer les guidelines
4. **Variables built-in** : Exploiter `${selection}`, `${file}`, et variables d'input
5. **Test avec Play Button** : Tester et raffiner les prompts dans l'éditeur

---

## 🚧 Limitations et considérations

### Limitations identifiées
- **Expérimental** : Les Prompt Files peuvent changer dans futures versions VS Code
- **Settings requis** : Nécessite activation de `chat.promptFiles`
- **Pas de validation** : Pas de vérification de syntaxe des prompts (contrairement aux chatmodes)

### Considérations pour notre framework
- **Cohérence avec chatmodes** : S'assurer que les prompts restent alignés avec nos chatmodes
- **Versioning** : Les prompt files doivent être versionnés avec le code
- **Documentation** : Maintenir une liste des prompts disponibles
- **Naming convention** : Convention de nommage claire (verbe-nom: `create-bracket`, `review-code`)

---

## 🎯 Prochaines étapes recommandées

### Phase 1: Design d'architecture (Tâche suivante)
1. Finaliser la structure de répertoires
2. Définir les conventions de nommage
3. Créer les templates de base
4. Documenter les patterns d'usage

### Phase 2: Implémentation
1. Créer les prompt files pour chaque chatmode
2. Implémenter les workflows Archon
3. Ajouter les générateurs paramétrés
4. Créer les prompts de review/validation

### Phase 3: Tests & validation
1. Tester chaque prompt avec son chatmode
2. Valider l'interaction Archon MCP
3. Documenter les exemples d'utilisation
4. Créer un guide de démarrage rapide

---

## 📚 Références

- [VS Code Prompt Files Documentation](https://code.visualstudio.com/docs/copilot/customization/prompt-files)
- [VS Code Custom Chat Modes](https://code.visualstudio.com/docs/copilot/customization/custom-chat-modes)
- [Awesome Copilot - Community Examples](https://github.com/github/awesome-copilot)
- [VS Code Settings Sync](https://code.visualstudio.com/docs/configure/settings-sync)

---

**Conclusion**: Les Prompt Files sont un complément **puissant** à notre framework multi-agent. Ils permettent de créer des **workflows standardisés et paramétrables** qui exploitent nos chatmodes spécialisés tout en s'intégrant parfaitement avec Archon MCP. L'implémentation proposée respecte les meilleures pratiques VS Code tout en s'adaptant à notre architecture existante.
