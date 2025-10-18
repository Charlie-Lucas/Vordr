# GitHub Copilot Configuration Index

## 📚 Documentation Principale

### Multi-Agent System (🆕 System Principal)

| Document | Description | Usage |
|----------|-------------|-------|
| **[MULTI_AGENT_SUMMARY.md](MULTI_AGENT_SUMMARY.md)** | 🎯 **COMMENCER ICI** - Résumé complet du système | Vue d'ensemble |
| **[MULTI_AGENT_README.md](MULTI_AGENT_README.md)** | Guide utilisateur et quick start | Apprendre à utiliser |
| **[MULTI_AGENT_WORKFLOW.md](MULTI_AGENT_WORKFLOW.md)** | Architecture détaillée et design | Comprendre le design |
| **[DEMO_MULTI_AGENT.md](DEMO_MULTI_AGENT.md)** | Démo complète "Robot Gripper" | Exemple concret |

### Archon Integration (Architecture Alternative)

| Document | Description | Usage |
|----------|-------------|-------|
| [COPILOT_ARCHON_INTEGRATION.md](COPILOT_ARCHON_INTEGRATION.md) | Architecture avancée avec modifications Archon | Référence future |

---

## 🤖 Chatmodes (Agents)

### Agents Actifs

| Chatmode | Agent Name | Rôle | Prompt Workflow |
|----------|------------|------|-----------------|
| [project-manager.chatmode.md](chatmodes/project-manager.chatmode.md) | `project-manager` | 🎯 META orchestrateur | Built-in |
| [3d-modeling-expert.chatmode.md](chatmodes/3d-modeling-expert.chatmode.md) | `3d-modeler` | 🎨 Modélisation CAD | [3d-modeler-check-tasks.prompt.md](prompts/3d-modeler-check-tasks.prompt.md) |
| [testing-simulation-expert.chatmode.md](chatmodes/testing-simulation-expert.chatmode.md) | `test-engineer` | 🧪 Tests & QA | [test-engineer-check-tasks.prompt.md](prompts/test-engineer-check-tasks.prompt.md) |
| [robotics-expert.chatmode.md](chatmodes/robotics-expert.chatmode.md) | `robotics-engineer` | 🤖 Robotics | (À créer) |
| [archon-expert.chatmode.md](chatmodes/archon-expert.chatmode.md) | N/A | 🎯 Archon config | Special purpose |

### Registry

- [_registry.json](chatmodes/_registry.json) - Metadata de tous les chatmodes

---

## 📋 Prompts

### Agent Workflows

| Prompt | Agent | Description |
|--------|-------|-------------|
| [3d-modeler-check-tasks.prompt.md](prompts/3d-modeler-check-tasks.prompt.md) | 3D Modeler | Task check & execution workflow |
| [test-engineer-check-tasks.prompt.md](prompts/test-engineer-check-tasks.prompt.md) | Test Engineer | Testing workflow with dependencies |

### Setup & Configuration

| Prompt | Description |
|--------|-------------|
| [generate-copilot-config.prompt.md](prompts/generate-copilot-config.prompt.md) | Génère config Copilot basée sur stack |
| [setup-archon.prompt.md](prompts/setup-archon.prompt.md) | Setup Archon pour nouveau projet |
| [setup-modeling-pipeline.prompt.md](prompts/setup-modeling-pipeline.prompt.md) | Setup pipeline modélisation 3D |

---

## 📖 Instructions

| Instruction | Application | Description |
|-------------|-------------|-------------|
| [archon-workflow.instructions.md](instructions/archon-workflow.instructions.md) | `**/*` | Workflow Archon de base |
| [multi-agent-coordination.instructions.md](instructions/multi-agent-coordination.instructions.md) | Tous agents | Protocole coordination multi-agents |

---

## 🔧 Workflows (Règles Automatisation - Future)

| Workflow | Trigger | Action |
|----------|---------|--------|
| [full-stack-feature.workflow.json](workflows/full-stack-feature.workflow.json) | Feature full-stack | Décompose en frontend/backend/testing |
| [3d-modeling-task.workflow.json](workflows/3d-modeling-task.workflow.json) | Tâche modeling | Enrichit avec guidelines et validation |
| [testing-task.workflow.json](workflows/testing-task.workflow.json) | Tâche testing | Enrichit avec coverage et patterns |

---

## 🗂️ Awesome Copilot Chatmodes (Référence)

Collection de chatmodes génériques dans [awesome-copilot-chatmodes/](awesome-copilot-chatmodes/).

Notables:
- `claude-code-system.chatmode.md` - System prompt Claude Code style
- `clean-code.chatmode.md` - Focus sur code quality
- `test-writer.chatmode.md` - Spécialisé tests
- `security-scout.chatmode.md` - Security focus

---

## 🚀 Quick Start Guide

### 1. Pour Commencer

Lire dans cet ordre:
1. [MULTI_AGENT_SUMMARY.md](MULTI_AGENT_SUMMARY.md) - Comprendre le concept
2. [MULTI_AGENT_README.md](MULTI_AGENT_README.md) - Apprendre à utiliser
3. [DEMO_MULTI_AGENT.md](DEMO_MULTI_AGENT.md) - Voir un exemple complet

### 2. Utiliser le Système

```bash
# Créer un projet dans Archon
# Via Archon UI ou MCP tools

# Invoquer le META pour décomposer une feature
@project-manager "Je veux créer X"

# Invoquer un agent directement
@3d-modeling-expert

# Check status
@project-manager "Status du projet?"
```

### 3. Ajouter un Nouvel Agent

1. Créer `.github/chatmodes/new-agent.chatmode.md`
2. Définir `Agent Name` (pour assignee)
3. Créer prompt workflow dans `.github/prompts/`
4. Ajouter à registry `.github/chatmodes/_registry.json`
5. Documenter dans README

---

## 🎯 Conventions

### Nommage

| Élément | Convention | Exemple |
|---------|-----------|---------|
| Agent Name (assignee) | kebab-case | `3d-modeler` |
| Chatmode File | kebab-case | `3d-modeling-expert.chatmode.md` |
| Prompt File | kebab-case | `3d-modeler-check-tasks.prompt.md` |
| Feature Name | kebab-case | `servo-bracket` |
| Task Title | Natural language | "Design SG90 servo bracket" |

### Metadata

```json
{
  "created_by": "agent-name",
  "started_at": "ISO-8601",
  "completed_at": "ISO-8601",
  "output": { /* agent-specific */ },
  "agent_context": { /* pour coordination */ },
  "validation": { /* résultats */ }
}
```

---

## 📊 Agent Registry

| Agent | Assignee | Chatmode | Status | Prompt |
|-------|----------|----------|--------|--------|
| Project Manager | `project-manager` | project-manager.chatmode.md | ✅ Active | Built-in |
| 3D Modeler | `3d-modeler` | 3d-modeling-expert.chatmode.md | ✅ Active | ✅ Created |
| Test Engineer | `test-engineer` | testing-simulation-expert.chatmode.md | ✅ Active | ✅ Created |
| Robotics Engineer | `robotics-engineer` | robotics-expert.chatmode.md | ⚠️ Partial | ⏳ TODO |
| Backend Dev | `backend-dev` | backend-expert.chatmode.md | ⏳ Future | ⏳ Future |
| Frontend Dev | `frontend-dev` | frontend-expert.chatmode.md | ⏳ Future | ⏳ Future |

---

## 🔍 Recherche Rapide

### Par Use Case

- **Créer une feature complexe** → [MULTI_AGENT_README.md#Workflow 1](MULTI_AGENT_README.md)
- **Setup nouveau projet** → [setup-archon.prompt.md](prompts/setup-archon.prompt.md)
- **Comprendre l'architecture** → [MULTI_AGENT_WORKFLOW.md](MULTI_AGENT_WORKFLOW.md)
- **Voir un exemple complet** → [DEMO_MULTI_AGENT.md](DEMO_MULTI_AGENT.md)
- **Ajouter un agent** → [MULTI_AGENT_README.md#Configuration](MULTI_AGENT_README.md)

### Par Agent

- **3D Modeler** → [3d-modeling-expert.chatmode.md](chatmodes/3d-modeling-expert.chatmode.md) + [Prompt](prompts/3d-modeler-check-tasks.prompt.md)
- **Test Engineer** → [testing-simulation-expert.chatmode.md](chatmodes/testing-simulation-expert.chatmode.md) + [Prompt](prompts/test-engineer-check-tasks.prompt.md)
- **Robotics Engineer** → [robotics-expert.chatmode.md](chatmodes/robotics-expert.chatmode.md)
- **Project Manager** → [project-manager.chatmode.md](chatmodes/project-manager.chatmode.md)

### Par Technologie

- **CadQuery / 3D Modeling** → [3d-modeling-expert.chatmode.md](chatmodes/3d-modeling-expert.chatmode.md)
- **PyTest / Testing** → [testing-simulation-expert.chatmode.md](chatmodes/testing-simulation-expert.chatmode.md)
- **Robotics / Kinematics** → [robotics-expert.chatmode.md](chatmodes/robotics-expert.chatmode.md)
- **Archon MCP** → [archon-expert.chatmode.md](chatmodes/archon-expert.chatmode.md)

---

## 🎓 Philosophie

> **"Un agent = Un chatmode spécialisé"**  
> **"Le META orchestre, les agents exécutent"**  
> **"Archon stocke, les prompts coordonnent"**

Cette approche transforme GitHub Copilot + Archon en une **plateforme multi-agents collaborative** sans toucher à l'infrastructure existante !

---

## 📝 Maintenance

### Ajouter un Document

1. Créer le fichier dans le bon dossier
2. Ajouter l'entrée dans cet index
3. Linker depuis documents liés
4. Mettre à jour la section "Quick Start" si applicable

### Ajouter un Agent

1. Créer chatmode dans `chatmodes/`
2. Créer prompt workflow dans `prompts/`
3. Ajouter à registry `chatmodes/_registry.json`
4. Mettre à jour "Agent Registry" dans cet index
5. Documenter use cases dans README

### Ajouter un Workflow Rule

1. Créer JSON dans `workflows/`
2. Documenter dans section Workflows
3. Tester avec cas réels
4. Ajuster selon feedback

---

**Version**: 1.0.0  
**Dernière mise à jour**: 2025-10-17  
**Maintainers**: Vordr Team
