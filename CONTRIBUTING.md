# 🤝 Guide de Contribution

Merci de votre intérêt pour contribuer à ce template GitHub Copilot ! Toutes les contributions sont les bienvenues.

## 📋 Types de Contributions

### 🐛 Rapporter des Bugs
- Utiliser les [GitHub Issues](../../issues)
- Décrire le problème clairement
- Inclure des étapes pour reproduire
- Mentionner votre environnement (OS, VS Code version, etc.)

### 💡 Proposer des Améliorations
- Ouvrir une [Discussion](../../discussions)
- Expliquer le cas d'usage
- Proposer une solution si possible

### 📝 Améliorer la Documentation
- Corriger les typos
- Ajouter des exemples
- Clarifier les instructions
- Traduire dans d'autres langues

### ✨ Ajouter des Fonctionnalités
- Instructions pour nouveaux langages
- Prompts pour nouvelles tâches
- Chat modes pour nouveaux rôles
- Serveurs MCP personnalisés

## 🚀 Processus de Contribution

### 1. Fork et Clone

```bash
# Fork le repo sur GitHub, puis :
git clone https://github.com/votre-username/repo-name.git
cd repo-name
```

### 2. Créer une Branche

```bash
git checkout -b feature/ma-super-fonctionnalite
# ou
git checkout -b fix/correction-bug
```

**Convention de nommage** :
- `feature/` : Nouvelle fonctionnalité
- `fix/` : Correction de bug
- `docs/` : Documentation uniquement
- `refactor/` : Refactoring sans changement de comportement

### 3. Faire vos Modifications

#### Ajouter une Instruction

Créer un fichier dans `.github/instructions/` :

```markdown
---
applyTo: "**/*.go"
description: "Go coding standards"
---

# Go Standards

- Use Go 1.21+
- Follow Effective Go guidelines
- ...
```

#### Ajouter un Prompt

Créer un fichier dans `.github/prompts/` :

```markdown
---
description: "Description courte du prompt"
mode: "agent"
tools: ["codebase"]
---

# Mon Nouveau Prompt

Instructions claires pour Copilot...
```

#### Ajouter un Chat Mode

Créer un fichier dans `.github/chatmodes/` :

```markdown
---
description: "Description du mode"
tools: ["codebase", "search"]
---

# Mon Chat Mode

Vous êtes un expert en...
```

### 4. Tester vos Modifications

- ✅ Vérifier que les fichiers sont bien détectés par VS Code
- ✅ Tester les prompts et chat modes
- ✅ S'assurer que la documentation est à jour
- ✅ Vérifier qu'il n'y a pas d'erreurs de syntaxe

### 5. Commit

```bash
git add .
git commit -m "feat: ajout instructions pour Go"
```

**Convention de commit** (Conventional Commits) :
- `feat:` Nouvelle fonctionnalité
- `fix:` Correction de bug
- `docs:` Documentation
- `style:` Formatage, pas de changement de code
- `refactor:` Refactoring
- `test:` Ajout de tests
- `chore:` Maintenance

### 6. Push et Pull Request

```bash
git push origin feature/ma-super-fonctionnalite
```

Puis sur GitHub :
1. Ouvrir une Pull Request
2. Remplir la description (template fourni)
3. Attendre la review

## 📏 Standards de Qualité

### Instructions Files

```markdown
---
applyTo: "**/*.ext"  # Pattern glob clair
description: "Description concise"
---

# Titre Clair

## Sections Organisées
- Point 1
- Point 2

## Exemples Concrets
\`\`\`language
// Code example
\`\`\`
```

**Checklist** :
- [ ] Frontmatter complet et valide
- [ ] Pattern `applyTo` précis
- [ ] Sections logiques et bien organisées
- [ ] Exemples de code inclus
- [ ] Pas de contenu dupliqué avec autres instructions

### Prompt Files

```markdown
---
description: "Action claire que le prompt effectue"
mode: "agent|ask|edit"
tools: ["tool1", "tool2"]  # Seulement les nécessaires
---

# Titre du Prompt

Description de la mission...

## Variables Utilisées
- ${selection}
- ${file}
```

**Checklist** :
- [ ] Description claire et concise
- [ ] Mode approprié au cas d'usage
- [ ] Tools minimaux nécessaires
- [ ] Instructions claires pour Copilot
- [ ] Variables documentées si utilisées
- [ ] Testé et fonctionnel

### Chat Modes

```markdown
---
description: "Rôle spécifique du mode"
tools: ["minimal", "set"]
model: "Optionnel"
---

# Nom du Mode

Définition du rôle et expertise...

## Format de Réponse
Structure attendue...
```

**Checklist** :
- [ ] Rôle clairement défini
- [ ] Expertise listée
- [ ] Approche documentée
- [ ] Format de réponse structuré
- [ ] Tools pertinents uniquement

### Documentation

- **Markdown** : Utiliser le formatage approprié
- **Liens** : Vérifier que tous les liens fonctionnent
- **Exemples** : Inclure des exemples pratiques
- **Clarté** : Écrire pour des débutants

## 🧪 Tests

Avant de soumettre :

1. **Tester dans VS Code**
   - Ouvrir le projet
   - Vérifier que les fichiers sont détectés
   - Tester les prompts/modes ajoutés

2. **Vérifier la Syntaxe**
   - Markdown valid
   - YAML frontmatter valid
   - JSON valid (pour mcp.json)

3. **Documentation**
   - README à jour si nécessaire
   - Exemples fonctionnels
   - Pas de liens cassés

## 📝 Template de Pull Request

```markdown
## Description
Brève description des changements

## Type de Changement
- [ ] Bug fix
- [ ] Nouvelle fonctionnalité
- [ ] Documentation
- [ ] Refactoring

## Changements
- Change 1
- Change 2

## Tests Effectués
- [ ] Testé dans VS Code
- [ ] Prompts/Modes fonctionnels
- [ ] Documentation à jour

## Screenshots (si applicable)
```

## ❓ Questions ?

- 💬 [Discussions GitHub](../../discussions)
- 📧 Email : [maintainer email]
- 📖 [Documentation](README.md)

## 🙏 Remerciements

Merci à tous les contributeurs qui améliorent ce template !

### Contributeurs

<!-- Mis à jour automatiquement -->
Voir [Contributors](../../graphs/contributors)

## 📜 Code of Conduct

Ce projet suit le [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md).

Soyez respectueux, constructif et bienveillant.

---

**Merci de contribuer ! 🎉**
