# Guide des Patterns et Bonnes Pratiques du Framework Vordr

Guide complet des patterns, conventions et bonnes pratiques pour développer avec et sur le meta-framework Vordr.

## 🎯 Vision du Framework

Vordr est un **meta-framework de développement IA-first** qui génère et maintient automatiquement l'infrastructure de développement assisté par IA pour n'importe quel projet.

### Principes Fondamentaux

1. **Convention over Configuration** - Détection automatique plutôt que configuration manuelle
2. **Self-Documenting** - Chaque élément contient sa provenance et sa version
3. **Layered Generation** - Composition par couches successives
4. **Progressive Disclosure** - Simplicité par défaut, complexité optionnelle
5. **Tool Composition** - Les outils MCP se composent entre eux

---

## 📐 Architecture en Couches

### Couche 1 : Meta-Framework (Vordr Core)

**Responsabilité** : Génération et maintenance de la configuration Copilot

**Composants** :

```
.github/
├── chatmodes/
│   └── framework-architect.chatmode.md    # Gère le meta-framework
├── instructions/
│   └── framework.instructions.md          # Patterns du framework
├── prompts/
│   ├── generate-copilot-stack.prompt.md   # Génère config
│   ├── add-chatmode.prompt.md
│   └── add-instructions.prompt.md
mcp-servers/
└── project-orchestrator/                  # MCP Makefile intelligent
```

**Quand modifier** :

- ✅ Ajout d'un nouveau pattern de génération
- ✅ Support d'un nouveau type de projet
- ✅ Amélioration des templates
- ❌ Jamais pour un besoin spécifique à UN projet

### Couche 2 : Configuration Projet

**Responsabilité** : Configuration spécifique au projet utilisateur

**Composants** :

```
.github/
├── chatmodes/
│   ├── architect.chatmode.md
│   ├── planner.chatmode.md
│   └── {framework}-expert.chatmode.md
├── instructions/
│   ├── {language}.instructions.md
│   └── {framework}.instructions.md
├── prompts/
│   └── {task}.prompt.md
```

**Caractéristiques** :

- Généré par Couche 1
- Personnalisable par projet
- Régénérable via `/generate-copilot-stack`

### Couche 3 : Code Projet

**Responsabilité** : Code métier du projet

**Interaction** :

- Utilise Couche 2 pour assistance IA
- Ignorant de Couche 1 (transparence)

---

## 🎨 Patterns de Génération

### Pattern 1 : Layered Generation

**Principe** : Composer la configuration par couches successives

**Implémentation** :

```python
def generate_copilot_stack(project_type: str) -> dict:
    """Generate complete Copilot configuration."""
    
    # Layer 1: Base (universel)
    config = {
        "chatmodes": [
            generate_chatmode("architect"),
            generate_chatmode("planner"),
            generate_chatmode("debugger"),
        ],
        "instructions": [],
        "prompts": [
            generate_prompt("generate-tests"),
            generate_prompt("code-review"),
        ]
    }
    
    # Layer 2: Language-specific
    if "typescript" in detected_languages:
        config["instructions"].append(
            generate_instructions("typescript")
        )
    
    if "python" in detected_languages:
        config["instructions"].append(
            generate_instructions("python")
        )
    
    # Layer 3: Framework-specific
    if project_type == "nextjs":
        config["chatmodes"].append(
            generate_chatmode("nextjs-expert")
        )
        config["instructions"].append(
            generate_instructions("nextjs")
        )
        config["prompts"].append(
            generate_prompt("optimize-bundle")
        )
    
    # Layer 4: Project customizations
    apply_customizations(config, user_preferences)
    
    return config
```

**Avantages** :

- ✅ Réutilisation maximale (base commune)
- ✅ Adaptation contextuelle (framework-specific)
- ✅ Extensibilité (nouvelles couches faciles)

### Pattern 2 : Self-Documenting Configuration

**Principe** : Chaque fichier généré contient ses métadonnées

**Implémentation** :

```markdown
---
description: "TypeScript coding standards"
applyTo: "**/*.ts,**/*.tsx"
generated_by: "framework-architect"
generated_at: "2025-10-17T14:30:00Z"
framework_version: "2.0.0"
project_type: "nextjs"
---

# Instructions TypeScript

[Content...]
```

**Métadonnées obligatoires** :

- `generated_by` - Outil/chatmode qui a généré
- `generated_at` - ISO 8601 timestamp
- `framework_version` - Version de Vordr

**Métadonnées optionnelles** :

- `project_type` - Type de projet détecté
- `customized` - `true` si modifié manuellement
- `dependencies` - Autres fichiers requis

**Avantages** :

- ✅ Traçabilité complète
- ✅ Détection de désynchronisation
- ✅ Migration facilitée

**Utilisation** :

```python
def is_outdated(file_path: Path) -> bool:
    """Check if generated file is outdated."""
    frontmatter = parse_frontmatter(file_path)
    
    if not frontmatter.get("generated_by"):
        return False  # Fichier manuel, ne pas régénérer
    
    file_version = frontmatter.get("framework_version")
    current_version = FRAMEWORK_VERSION
    
    return semver.compare(file_version, current_version) < 0
```

### Pattern 3 : Convention over Configuration

**Principe** : Détecter automatiquement au lieu de demander

**Implémentation** :

```python
def detect_project_type(workspace: Path) -> ProjectType:
    """Auto-detect project type from workspace files."""
    
    # Check package.json
    if (workspace / "package.json").exists():
        package = json.loads((workspace / "package.json").read_text())
        deps = {**package.get("dependencies", {}), 
                **package.get("devDependencies", {})}
        
        if "next" in deps:
            return ProjectType.NEXTJS
        if "react" in deps:
            return ProjectType.REACT
        if "vue" in deps:
            return ProjectType.VUE
        if "express" in deps:
            return ProjectType.EXPRESS
    
    # Check Python files
    if (workspace / "pyproject.toml").exists():
        toml = tomli.loads((workspace / "pyproject.toml").read_text())
        deps = toml.get("project", {}).get("dependencies", [])
        
        if any("fastapi" in d for d in deps):
            return ProjectType.FASTAPI
        if any("django" in d for d in deps):
            return ProjectType.DJANGO
    
    # Check other languages
    if (workspace / "Cargo.toml").exists():
        return ProjectType.RUST
    
    if (workspace / "go.mod").exists():
        return ProjectType.GO
    
    return ProjectType.UNKNOWN
```

**Heuristiques** :

| Fichier | Type Détecté |
| ------- | ------------ |
| `next.config.js` | Next.js |
| `vite.config.ts` | Vite |
| `tsconfig.json` | TypeScript |
| `jest.config.js` | Jest |
| `playwright.config.ts` | Playwright |
| `tailwind.config.js` | Tailwind CSS |

**Avantages** :

- ✅ Zéro configuration pour cas communs
- ✅ Expérience développeur améliorée
- ✅ Moins d'erreurs utilisateur

### Pattern 4 : Progressive Disclosure

**Principe** : Interface simple par défaut, options avancées disponibles

**Niveaux de complexité** :

```
# Niveau 1 : Simple (90% cas d'usage)
/generate-copilot-stack

# Niveau 2 : Options courantes (9% cas d'usage)
/generate-copilot-stack --project-type nextjs

# Niveau 3 : Configuration avancée (1% cas d'usage)
/generate-copilot-stack \
  --project-type nextjs \
  --chatmodes architect,planner,debugger,nextjs-expert,seo-expert \
  --languages typescript,css \
  --custom-tools myorg/analytics-mcp \
  --template-overrides ./my-templates/
```

**Implémentation** :

```python
def generate_copilot_stack(
    # Niveau 1: Pas de params
    project_type: Optional[str] = None,
    
    # Niveau 2: Options simples
    force: bool = False,
    no_prompts: bool = False,
    
    # Niveau 3: Configuration avancée
    chatmodes: Optional[list[str]] = None,
    languages: Optional[list[str]] = None,
    custom_tools: Optional[list[str]] = None,
    template_overrides: Optional[Path] = None,
) -> GenerationResult:
    # Auto-detect si non fourni
    if project_type is None:
        project_type = detect_project_type()
    
    # Defaults intelligents
    if chatmodes is None:
        chatmodes = default_chatmodes_for(project_type)
    
    # [...]
```

**Documentation graduée** :

```markdown
## Quick Start

/generate-copilot-stack

## Common Options

--force              Overwrite existing files
--no-prompts         Skip prompt generation
--project-type TYPE  Force specific project type

## Advanced Options

See `docs/guides/07-framework-patterns.md#advanced-generation`
```

### Pattern 5 : Tool Composition

**Principe** : Les tools MCP se composent pour créer des workflows complexes

**Implémentation** :

```python
@server.tool()
async def full_ci_cycle() -> dict:
    """Run complete CI: lint → test → build → security."""
    
    results = {}
    
    # Composition séquentielle avec validation
    results["lint"] = await lint()
    if results["lint"]["status"] != "success":
        return early_exit("lint", results)
    
    results["test"] = await test(coverage=True)
    if results["test"]["coverage"] < 80:
        results["warning"] = "Coverage below 80%"
    
    results["build"] = await build()
    if results["build"]["status"] != "success":
        return early_exit("build", results)
    
    results["security"] = await security_scan()
    
    return {
        "status": "success",
        "duration": sum_durations(results),
        "results": results
    }

@server.tool()
async def deploy_with_checks(env: str) -> dict:
    """Deploy only if all checks pass."""
    
    # Composition avec préconditions
    ci_result = await full_ci_cycle()
    if ci_result["status"] != "success":
        return {
            "status": "blocked",
            "reason": "CI checks failed",
            "details": ci_result
        }
    
    # Déploiement seulement si CI OK
    return await deploy(environment=env)
```

**Patterns de composition** :

1. **Séquentiel** : `A → B → C`
2. **Parallèle** : `[A, B, C]` simultaneously
3. **Conditionnel** : `if A.success then B`
4. **Retry** : `retry(A, max_attempts=3)`

**Avantages** :

- ✅ Workflows complexes sans code nouveau
- ✅ Réutilisation maximale
- ✅ Fail-fast intelligent

---

## 🔧 MCP Server comme "Makefile Intelligent"

### Comparaison Makefile vs MCP

| Feature | Makefile | MCP Orchestrator |
| ------- | -------- | ---------------- |
| Syntaxe | Make | Python |
| Détection contexte | ❌ | ✅ Auto-detect |
| Validation inputs | ❌ | ✅ Schemas JSON |
| Retour structuré | ❌ | ✅ JSON + insights |
| Introspection | ❌ | ✅ Tools listés |
| Composition | Limited | ✅ Tools composent |
| Documentation | Comments | ✅ Auto-generated |
| Intégration IA | ❌ | ✅ Native |

### Tools Standards à Implémenter

#### 1. Project Lifecycle

```python
@server.tool()
async def build(target: str = "all") -> BuildResult:
    """Build the project with intelligent detection."""
    
@server.tool()
async def clean(deep: bool = False) -> CleanResult:
    """Clean build artifacts."""
    
@server.tool()
async def watch(targets: list[str] = ["all"]) -> WatchHandle:
    """Watch for changes and rebuild."""
```

#### 2. Testing

```python
@server.tool()
async def test(
    pattern: str = "**/*.test.*",
    coverage: bool = True,
    watch: bool = False
) -> TestResult:
    """Run tests with optional coverage."""
    
@server.tool()
async def test_e2e(
    browser: str = "chromium",
    headed: bool = False
) -> E2EResult:
    """Run end-to-end tests."""
```

#### 3. Code Quality

```python
@server.tool()
async def lint(fix: bool = False) -> LintResult:
    """Lint code with optional auto-fix."""
    
@server.tool()
async def format_code(check_only: bool = False) -> FormatResult:
    """Format code (Prettier, Black, etc.)."""
    
@server.tool()
async def type_check() -> TypeCheckResult:
    """Run type checker (TypeScript, mypy)."""
```

#### 4. Deployment

```python
@server.tool()
async def deploy(
    environment: str,
    dry_run: bool = False
) -> DeployResult:
    """Deploy to specified environment."""
    
@server.tool()
async def rollback(
    environment: str,
    version: Optional[str] = None
) -> RollbackResult:
    """Rollback to previous version."""
```

#### 5. Scaffolding

```python
@server.tool()
async def scaffold_component(
    name: str,
    type: str,
    framework: Optional[str] = None
) -> ScaffoldResult:
    """Generate new component with tests."""
    
@server.tool()
async def scaffold_test(
    file_path: str,
    test_type: str = "unit"
) -> ScaffoldResult:
    """Generate test file for existing code."""
```

#### 6. Analysis

```python
@server.tool()
async def analyze_dependencies() -> DependencyReport:
    """Analyze project dependencies."""
    
@server.tool()
async def analyze_bundle() -> BundleReport:
    """Analyze bundle size and composition."""
    
@server.tool()
async def analyze_coverage() -> CoverageReport:
    """Analyze test coverage."""
```

#### 7. Meta-Framework Operations

```python
@server.tool()
async def generate_copilot_stack(
    project_type: Optional[str] = None
) -> GenerationResult:
    """Generate Copilot configuration."""
    
@server.tool()
async def add_chatmode(
    role: str,
    expertise: list[str]
) -> ChatmodeResult:
    """Add new chatmode."""
    
@server.tool()
async def validate_copilot_config() -> ValidationResult:
    """Validate Copilot configuration."""
```

### Structure Recommandée

```python
# mcp-servers/project-orchestrator/server.py
from mcp import Server
from tools import build, test, deploy, scaffold, analyze, copilot
from detectors import detect_project, detect_package_manager

server = Server("project-orchestrator")

# Register all tools
server.register_tool(build.build)
server.register_tool(build.clean)
server.register_tool(test.test)
server.register_tool(test.test_e2e)
server.register_tool(deploy.deploy)
server.register_tool(scaffold.scaffold_component)
server.register_tool(analyze.analyze_dependencies)
server.register_tool(copilot.generate_copilot_stack)

# Auto-detection au démarrage
@server.on_startup
async def on_startup():
    project_info = await detect_project()
    server.context["project"] = project_info
    print(f"Detected: {project_info.type}")
```

---

## 📝 Conventions et Standards

### Nommage des Fichiers

**Chatmodes** : `{role}.chatmode.md`

- ✅ `architect.chatmode.md`
- ✅ `nextjs-expert.chatmode.md`
- ❌ `ArchitectMode.md`
- ❌ `chatmode-architect.md`

**Instructions** : `{language-or-framework}.instructions.md`

- ✅ `typescript.instructions.md`
- ✅ `nextjs.instructions.md`
- ❌ `TypeScriptInstructions.md`
- ❌ `instructions-typescript.md`

**Prompts** : `{task}.prompt.md`

- ✅ `generate-tests.prompt.md`
- ✅ `optimize-bundle.prompt.md`
- ❌ `GenerateTests.md`
- ❌ `prompt-generate-tests.md`

### Frontmatter YAML

**Chatmodes** :

```yaml
---
description: "Short description"
tools: ["codebase", "search", "edit"]
model: "Claude Sonnet 4"
---
```

**Instructions** :

```yaml
---
applyTo: "**/*.ts,**/*.tsx"
description: "TypeScript standards"
---
```

**Prompts** :

```yaml
---
description: "What this prompt does"
mode: "agent"
tools: ["codebase", "edit"]
---
```

### Structure des Chatmodes

```markdown
---
[frontmatter]
---

# Mode {Role Name}

Brief description of expertise.

## 🎯 Votre Expertise

- Domain 1
- Domain 2
- Domain 3

## 🛠️ Votre Approche

### Quand un utilisateur demande {Task}

1. Step 1
2. Step 2
3. Step 3

## 📚 Références

- Documentation links

## 💡 Exemples

### Exemple 1: {Use Case}

**User**: Question
**Vous**: Detailed answer

---

[Principles and guidelines]
```

### Structure des Instructions

```markdown
---
[frontmatter]
---

# Instructions {Language/Framework}

Brief intro.

## 📐 Standards de Code

### Naming Conventions
### File Structure

## ✅ Bonnes Pratiques

1. Practice with code example
2. Practice with code example

## ❌ Anti-Patterns

1. Anti-pattern with bad/good examples

## 🧪 Tests

Testing guidelines.

## 📚 Références

- Links
```

### Structure des Prompts

```markdown
---
[frontmatter]
---

# {Prompt Title}

Description.

## 📋 Process

### Input
### Analysis
### Output

## 💡 Examples

### Example 1: {Scenario}

Input/Output

## ✅ Validation

Checklist
```

---

## 🧪 Testing du Framework

### Tests du MCP Server

```python
# tests/mcp/test_project_orchestrator.py
import pytest
from mcp_servers.project_orchestrator.server import server

@pytest.mark.asyncio
async def test_generate_copilot_stack():
    result = await server.call_tool(
        "generate_copilot_stack",
        {"project_type": "nextjs"}
    )
    
    assert result["status"] == "success"
    assert "chatmodes" in result["generated"]
    assert result["generated"]["chatmodes"] >= 4

@pytest.mark.asyncio
async def test_detect_project():
    result = await server.call_tool(
        "detect_project",
        {}
    )
    
    assert result["project_type"] in [
        "nextjs", "react", "python", "rust", "go"
    ]
```

### Tests des Générateurs

```python
# tests/generators/test_chatmode_generator.py
from mcp_servers.project_orchestrator.generators import ChatmodeGenerator

def test_generate_chatmode():
    gen = ChatmodeGenerator()
    content = gen.generate(
        role="database-optimizer",
        expertise=["Query optimization", "Indexing"]
    )
    
    assert "# Mode Database Optimizer" in content
    assert "Query optimization" in content
    assert "---\n" in content  # Has frontmatter
```

---

## 📚 Références

- **ADR-001** : Project Vision & Core Principles
- **ADR-002** : Folder Structure & Organization
- **ADR-003** : MCP Servers Architecture
- **ADR-004** : Meta-Framework Pattern
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [GitHub Copilot Extensibility](https://code.visualstudio.com/docs/copilot/copilot-extensibility-overview)

---

## 📝 Changelog

- **2025-10-17** : Création du guide des patterns et bonnes pratiques
