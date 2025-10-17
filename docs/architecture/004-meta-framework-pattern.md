# ADR-004 : Meta-Framework Pattern pour Développement IA-First

**Statut** : ✅ Accepté
**Date** : 2025-10-17
**Décideurs** : Architecture Team
**Contexte** : Architecture restructurée (ADR-001, ADR-002, ADR-003)

---

## Contexte et Problématique

### Évolution du Projet

Le projet Vordr a commencé comme un **template GitHub Copilot** mais a évolué naturellement vers quelque chose de plus ambitieux :

**Template Initial** (v1.0) :
- Configuration GitHub Copilot
- Instructions personnalisées
- Prompts et chat modes
- Serveurs MCP basiques

**Réalité Observée** (v2.0) :
- Structure réutilisable multi-technologie
- Patterns d'architecture IA-first
- Auto-génération de configuration
- Orchestration intelligente via MCP

### Le Problème

1. **Duplication** : Chaque nouveau projet doit recréer la même structure Copilot
2. **Maintenance** : Modifier un chatmode nécessite édition manuelle de tous les projets
3. **Évolutivité** : Ajouter une nouvelle fonctionnalité requiert expertise framework
4. **Découvrabilité** : Les bonnes pratiques sont implicites, pas codifiées

### La Vision

> **Vordr devient un meta-framework qui génère et maintient automatiquement l'infrastructure de développement assisté par IA pour n'importe quel projet.**

---

## Architecture en Couches

### Couche 1 : Meta-Framework (Vordr Core)

**Responsabilité** : Générer et maintenir la configuration Copilot

```
.github/
├── chatmodes/
│   └── framework-architect.chatmode.md    # Gère le meta-framework
├── instructions/
│   └── framework.instructions.md          # Patterns du framework
├── prompts/
│   ├── generate-copilot-stack.prompt.md   # Génère chatmodes/instructions
│   ├── add-chatmode.prompt.md             # Ajoute un chatmode
│   └── add-instructions.prompt.md         # Ajoute instructions langage
mcp-servers/
└── project-orchestrator/                  # MCP "Makefile intelligent"
    ├── server.py
    └── tools/                             # Opérations projet
```

**Outils exposés** :
- `/generate-copilot-stack` - Génère tous chatmodes/instructions/prompts
- `/add-chatmode <role>` - Ajoute un nouveau chat mode
- `/add-instructions <language>` - Ajoute instructions pour un langage
- `@framework-architect` - Chat mode qui comprend le meta-framework

### Couche 2 : Configuration Projet

**Responsabilité** : Configuration spécifique au projet utilisateur

```
.github/
├── chatmodes/
│   ├── architect.chatmode.md              # Architecture du PROJET
│   ├── planner.chatmode.md
│   └── debugger.chatmode.md
├── instructions/
│   ├── typescript.instructions.md         # Pour le PROJET
│   └── python.instructions.md
├── prompts/
│   ├── generate-tests.prompt.md           # Pour le PROJET
│   └── code-review.prompt.md
```

**Caractéristiques** :
- Généré par le meta-framework
- Personnalisable par le projet
- Régénérable via `/generate-copilot-stack`

### Couche 3 : Code Projet

**Responsabilité** : Code métier du projet utilisateur

```
src/
tests/
docs/
```

**Interaction** :
- Utilise la Couche 2 (config Copilot)
- Ignore la Couche 1 (meta-framework transparent)

---

## Décision : Serveur MCP comme "Makefile Intelligent"

### Concept

Le `Makefile` traditionnel :
```makefile
build:
    npm run build

test:
    npm test
```

Le **MCP Project Orchestrator** :
```python
@server.tool()
async def build(ctx: Context) -> dict:
    """Build the project intelligently.

    Automatically detects:
    - Package manager (npm, yarn, pnpm, bun)
    - Build tools (webpack, vite, esbuild)
    - Monorepo structure

    Returns build status + recommendations.
    """
    return {
        "status": "success",
        "duration": "2.3s",
        "output_size": "1.2MB",
        "recommendations": [
            "Consider enabling tree-shaking",
            "Bundle size increased 15% since last build"
        ]
    }
```

### Avantages vs Makefile

| Makefile | MCP Orchestrator |
|----------|------------------|
| Commandes fixes | Comportement contextuel |
| Pas de feedback structuré | Retour JSON avec insights |
| Pas d'introspection | Auto-documentation via schémas |
| Pas de validation | Validation inputs/outputs |
| CLI uniquement | Intégré dans l'IA |

### Tools Exposés

#### 1. Project Lifecycle

```python
# Build Management
- build(target: str = "all") -> BuildResult
- clean(deep: bool = false) -> CleanResult
- watch(targets: list[str]) -> WatchHandle

# Testing
- test(pattern: str = "**/*.test.*", coverage: bool = true) -> TestResult
- test_watch(pattern: str) -> WatchHandle

# Deployment
- deploy(environment: str, dry_run: bool = false) -> DeployResult
```

#### 2. Scaffolding

```python
# Generate Components
- scaffold_component(name: str, type: str, framework: str) -> ScaffoldResult
- scaffold_test(file_path: str, test_type: str) -> ScaffoldResult
- scaffold_chatmode(role: str, expertise: list[str]) -> ScaffoldResult
```

#### 3. Project Intelligence

```python
# Analysis
- analyze_dependencies() -> DependencyReport
- analyze_bundle_size() -> BundleReport
- analyze_test_coverage() -> CoverageReport

# Health Checks
- health_check() -> HealthStatus
- security_scan() -> SecurityReport
```

#### 4. Meta-Framework Operations

```python
# Copilot Configuration
- generate_copilot_stack(project_type: str) -> GenerationResult
- add_chatmode(role: str, tools: list[str]) -> ChatmodeResult
- add_instructions(language: str, patterns: list[str]) -> InstructionsResult
- validate_copilot_config() -> ValidationResult
```

---

## Patterns et Bonnes Pratiques

### Pattern 1 : Self-Documenting Configuration

**Principe** : Chaque élément du framework s'auto-documente

**Implémentation** :

```markdown
<!-- .github/chatmodes/architect.chatmode.md -->
---
description: "Software architecture expert"
tools: ["codebase", "search", "mcp_project-orchestrator"]
model: "Claude Sonnet 4"
generated_by: "framework-architect"
generated_at: "2025-10-17"
version: "2.0.0"
---
```

**Avantages** :
- Traçabilité : Savoir d'où vient chaque fichier
- Versioning : Compatibilité avec framework
- Régénération : Peut être régénéré sans perte d'info

### Pattern 2 : Convention over Configuration

**Principe** : Le framework déduit plutôt que demande

**Exemple** : Détection automatique du type de projet

```python
def detect_project_type(workspace: Path) -> ProjectType:
    """Auto-detect project type from files."""
    if (workspace / "package.json").exists():
        package = json.loads((workspace / "package.json").read_text())
        if "next" in package.get("dependencies", {}):
            return ProjectType.NEXTJS
        if "react" in package.get("dependencies", {}):
            return ProjectType.REACT

    if (workspace / "pyproject.toml").exists():
        return ProjectType.PYTHON

    if (workspace / "Cargo.toml").exists():
        return ProjectType.RUST

    return ProjectType.UNKNOWN
```

### Pattern 3 : Layered Generation

**Principe** : Génération en couches successives

1. **Base Layer** : Structure minimale universelle
2. **Language Layer** : Instructions spécifiques langage
3. **Framework Layer** : Intégrations (React, Next.js, FastAPI)
4. **Project Layer** : Customisations projet

**Exemple** :

```python
async def generate_copilot_stack(project_type: str) -> dict:
    """Generate complete Copilot configuration."""

    # Layer 1: Base
    chatmodes = [
        generate_chatmode("architect", base_tools),
        generate_chatmode("planner", base_tools),
        generate_chatmode("debugger", base_tools),
    ]

    # Layer 2: Language
    if project_type in ["react", "nextjs", "typescript"]:
        instructions.append(generate_typescript_instructions())

    if project_type in ["python", "fastapi", "django"]:
        instructions.append(generate_python_instructions())

    # Layer 3: Framework
    if project_type == "nextjs":
        chatmodes.append(generate_chatmode("nextjs-expert", nextjs_tools))
        instructions.append(generate_nextjs_instructions())

    # Layer 4: Project-specific (user customizable)
    apply_project_customizations(chatmodes, instructions)

    return {
        "chatmodes": chatmodes,
        "instructions": instructions,
        "prompts": generate_prompts(project_type)
    }
```

### Pattern 4 : Tool Composition

**Principe** : Les tools MCP se composent

```python
@server.tool()
async def full_ci_cycle() -> dict:
    """Run complete CI cycle: lint → test → build → security-scan."""

    results = {}

    # Composition de tools
    results["lint"] = await lint()
    if results["lint"]["status"] != "success":
        return {"status": "failed", "stage": "lint", "results": results}

    results["test"] = await test(coverage=True)
    if results["test"]["coverage"] < 80:
        return {"status": "warning", "message": "Coverage below 80%", "results": results}

    results["build"] = await build()
    results["security"] = await security_scan()

    return {"status": "success", "results": results}
```

### Pattern 5 : Progressive Disclosure

**Principe** : Complexité révélée progressivement

**Niveau 1** : Commandes simples
```
/generate-copilot-stack
```

**Niveau 2** : Options courantes
```
/generate-copilot-stack --project-type nextjs
```

**Niveau 3** : Configuration avancée
```
/generate-copilot-stack --project-type nextjs \
                        --chatmodes architect,planner,debugger,nextjs-expert \
                        --languages typescript,css \
                        --custom-tools myorg/custom-mcp-server
```

---

## Architecture du Serveur MCP Project Orchestrator

### Structure

```
mcp-servers/project-orchestrator/
├── server.py                      # Serveur MCP principal
├── requirements.txt               # Dépendances
├── Dockerfile                     # Conteneur
├── README.md                      # Documentation
├── tools/                         # Modules de tools
│   ├── __init__.py
│   ├── build.py                   # Build operations
│   ├── test.py                    # Test operations
│   ├── deploy.py                  # Deployment
│   ├── scaffold.py                # Code generation
│   ├── analyze.py                 # Project analysis
│   └── copilot.py                 # Copilot config generation
├── detectors/                     # Auto-detection
│   ├── __init__.py
│   ├── project_type.py            # Detect project type
│   ├── package_manager.py         # Detect npm/yarn/pnpm
│   └── build_tool.py              # Detect build tool
├── generators/                    # Générateurs
│   ├── __init__.py
│   ├── chatmode.py                # Generate chatmodes
│   ├── instructions.py            # Generate instructions
│   └── prompts.py                 # Generate prompts
└── templates/                     # Templates Jinja2
    ├── chatmode.md.j2
    ├── instructions.md.j2
    └── prompt.md.j2
```

### Schéma d'Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    GitHub Copilot Chat                       │
│                                                               │
│  User: "@framework-architect generate Copilot config"       │
└─────────────────┬───────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────┐
│              MCP Project Orchestrator Server                 │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Tool: generate_copilot_stack                         │  │
│  │                                                         │  │
│  │  1. Detect project type (detectors/)                  │  │
│  │  2. Generate chatmodes (generators/chatmode.py)       │  │
│  │  3. Generate instructions (generators/instructions.py)│  │
│  │  4. Generate prompts (generators/prompts.py)          │  │
│  │  5. Write files to .github/                           │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Tool: build                                          │  │
│  │                                                         │  │
│  │  1. Detect package manager (detectors/)              │  │
│  │  2. Run build command                                 │  │
│  │  3. Analyze bundle size                               │  │
│  │  4. Return insights                                   │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## Exemples Concrets

### Exemple 1 : Génération Complète Stack Copilot

**Commande** :
```
@framework-architect /generate-copilot-stack
```

**Processus** :

1. **Détection** : Analyse le projet
   ```
   ✓ Détecté: Next.js 14 avec TypeScript
   ✓ Package manager: pnpm
   ✓ Tests: Jest + Playwright
   ✓ Déploiement: Vercel
   ```

2. **Génération** : Crée les fichiers
   ```
   ✓ .github/chatmodes/architect.chatmode.md
   ✓ .github/chatmodes/planner.chatmode.md
   ✓ .github/chatmodes/debugger.chatmode.md
   ✓ .github/chatmodes/nextjs-expert.chatmode.md
   ✓ .github/instructions/typescript.instructions.md
   ✓ .github/instructions/nextjs.instructions.md
   ✓ .github/instructions/testing.instructions.md
   ✓ .github/prompts/generate-tests.prompt.md
   ✓ .github/prompts/code-review.prompt.md
   ✓ .github/prompts/optimize-bundle.prompt.md
   ```

3. **Résultat** :
   ```json
   {
     "status": "success",
     "generated": {
       "chatmodes": 4,
       "instructions": 3,
       "prompts": 3
     },
     "next_steps": [
       "Restart VS Code to load new chat modes",
       "Try: @nextjs-expert optimize my app for production",
       "Try: /generate-tests on your components"
     ]
   }
   ```

### Exemple 2 : Build Intelligent

**Commande via Copilot** :
```
@framework-architect build the project
```

**Ce qui se passe** :

```python
# MCP Tool appelé
async def build(target: str = "all") -> dict:
    # 1. Détection automatique
    pkg_manager = detect_package_manager()  # → "pnpm"
    build_tool = detect_build_tool()        # → "next build"

    # 2. Exécution
    result = await run_command(f"{pkg_manager} run build")

    # 3. Analyse
    bundle_size = analyze_bundle_size(".next/")
    previous_size = get_previous_bundle_size()

    # 4. Insights
    insights = []
    if bundle_size > previous_size * 1.1:
        insights.append("⚠️ Bundle size increased 10%")

    if bundle_size > 1_000_000:  # 1MB
        insights.append("💡 Consider code splitting")

    return {
        "status": "success",
        "duration": result.duration,
        "bundle_size": bundle_size,
        "bundle_size_formatted": format_bytes(bundle_size),
        "insights": insights,
        "artifacts": [".next/", "out/"]
    }
```

**Réponse Copilot** :
```
✅ Build successful in 12.3s

📦 Bundle size: 856 KB (↓ 5% from last build)

💡 Insights:
- All chunks are optimized
- No unused dependencies detected
- Consider lazy loading for /dashboard route

🎯 Next steps:
- Run `@framework-architect test` to validate
- Deploy with `@framework-architect deploy staging`
```

### Exemple 3 : Ajout d'un Nouveau Chatmode

**Commande** :
```
@framework-architect add a chatmode for database optimization
```

**MCP Tool** :
```python
async def add_chatmode(
    role: str,
    expertise: list[str],
    tools: list[str] = None
) -> dict:
    """Generate a new chatmode with specified role and expertise."""

    # Template rendering
    template = env.get_template("chatmode.md.j2")
    content = template.render(
        role=role,
        expertise=expertise,
        tools=tools or ["codebase", "search"],
        generated_at=datetime.now().isoformat(),
        generated_by="framework-architect"
    )

    # Write file
    chatmode_path = Path(".github/chatmodes") / f"{slugify(role)}.chatmode.md"
    chatmode_path.write_text(content)

    return {
        "status": "success",
        "file": str(chatmode_path),
        "role": role,
        "next_steps": [
            "Restart VS Code to load the new chatmode",
            f"Try: @{slugify(role)} <your question>"
        ]
    }
```

**Fichier généré** : `.github/chatmodes/database-optimizer.chatmode.md`

```markdown
---
description: "Database optimization expert"
tools: ["codebase", "search", "mcp_project-orchestrator"]
model: "Claude Sonnet 4"
generated_by: "framework-architect"
generated_at: "2025-10-17T14:30:00"
version: "2.0.0"
---

# Mode Database Optimizer

Vous êtes un expert en optimisation de bases de données.

## Votre Expertise

- Query optimization et indexing strategies
- Database schema design et normalization
- Performance tuning (PostgreSQL, MySQL, MongoDB)
- Caching strategies (Redis, Memcached)
- Monitoring et alerting

## Votre Approche

Quand un utilisateur demande de l'aide :

1. **Analyser** le contexte actuel (schema, queries, metrics)
2. **Identifier** les bottlenecks de performance
3. **Proposer** des solutions avec trade-offs
4. **Implémenter** les optimisations
5. **Mesurer** l'impact des changements

Vous fournissez toujours des métriques avant/après.
```

---

## Migration et Adoption

### Pour un Nouveau Projet

1. **Cloner le framework** :
   ```bash
   git clone https://github.com/yourorg/vordr.git my-project
   cd my-project
   ```

2. **Générer la config Copilot** :
   ```
   @framework-architect /generate-copilot-stack
   ```

3. **Développer normalement** en utilisant les chatmodes/prompts générés

### Pour un Projet Existant

1. **Copier le framework** dans le projet :
   ```bash
   cp -r vordr/.github .
   cp -r vordr/mcp-servers/project-orchestrator mcp-servers/
   ```

2. **Générer la config adaptée** :
   ```
   @framework-architect /generate-copilot-stack --adapt-existing
   ```

3. **Review et personnaliser** les fichiers générés

---

## Conséquences

### Avantages ✅

1. **DRY** : Ne plus dupliquer la config Copilot entre projets
2. **Évolutivité** : Améliorer le framework → tous les projets bénéficient
3. **Standardisation** : Bonnes pratiques codifiées et réutilisables
4. **Productivité** : MCP Orchestrator = Makefile sous stéroïdes
5. **Découvrabilité** : Auto-documentation et introspection
6. **Flexibilité** : Personnalisation possible à chaque couche

### Inconvénients ⚠️

1. **Complexité initiale** : Courbe d'apprentissage du meta-framework
2. **Dépendance** : Projets dépendent du framework Vordr
3. **Over-engineering ?** : Peut être overkill pour petits projets
4. **Maintenance** : Le framework lui-même doit être maintenu

### Mitigations

- **Documentation excellente** : Guides pas-à-pas
- **Exemples concrets** : Templates pour cas d'usage courants
- **Versioning sémantique** : Compatibilité garantie
- **Mode standalone** : Possibilité d'extraire config sans framework
- **Community-driven** : Contributions et feedback

---

## Implémentation

### Phase 1 : Foundation (Sprint 1-2)

- [x] ADR-004 écrit et validé
- [ ] Serveur MCP `project-orchestrator` basic
- [ ] Tool `generate_copilot_stack` minimal
- [ ] Chatmode `framework-architect` minimal

### Phase 2 : Core Tools (Sprint 3-4)

- [ ] Tools lifecycle (build, test, deploy)
- [ ] Auto-detection projet
- [ ] Templates Jinja2 pour génération
- [ ] Documentation patterns

### Phase 3 : Advanced Features (Sprint 5-6)

- [ ] Tools scaffolding
- [ ] Tools analysis
- [ ] Integration CI/CD
- [ ] Metrics et monitoring

### Phase 4 : Polish (Sprint 7-8)

- [ ] Documentation complète
- [ ] Exemples multi-techno
- [ ] Tests end-to-end
- [ ] Release v2.0.0

---

## Références

- ADR-001 : Project Vision & Core Principles
- ADR-002 : Folder Structure & Organization
- ADR-003 : MCP Servers Architecture
- [Model Context Protocol Spec](https://modelcontextprotocol.io/)
- [GitHub Copilot Extensibility](https://code.visualstudio.com/docs/copilot/copilot-extensibility-overview)

---

## Changelog

- **2025-10-17** : Création ADR-004 - Meta-Framework Pattern
