# 🚀 Guide de Démarrage Rapide

Guide pour être opérationnel en **5 minutes** avec ce template GitHub Copilot.

## ✅ Prérequis

- [ ] VS Code installé (version 1.90+)
- [ ] Extension GitHub Copilot installée
- [ ] Extension GitHub Copilot Chat installée
- [ ] Accès à GitHub Copilot (licence active)
- [ ] Docker (optionnel, pour les serveurs MCP)

## 📋 Étapes d'Installation

### 1️⃣ Cloner et Ouvrir (30 secondes)

```bash
git clone <url-du-template>
cd <nom-du-projet>
code .
```

### 2️⃣ Installer les Extensions (1 minute)

VS Code affichera une notification pour installer les extensions recommandées.

**Cliquez sur "Install All"** ou installez manuellement :
- GitHub Copilot
- GitHub Copilot Chat
- GitLens (recommandé)
- ESLint / Prettier (selon votre stack)

### 3️⃣ Vérifier la Configuration (30 secondes)

Ouvrir le Chat Copilot : `Ctrl+Alt+I` (ou `Cmd+Alt+I` sur Mac)

Vous devriez voir :
- Le sélecteur de mode (Ask / Edit / Agent)
- L'icône "Configure Chat" en haut à droite

Cliquer sur "Configure Chat" → vous verrez :
- ✅ Instructions
- ✅ Prompt Files
- ✅ Modes

### 4️⃣ Tester les Instructions (1 minute)

**Créer un fichier de test** :
```bash
touch test.ts
```

**Ouvrir le fichier** et dans le Chat, demander :
```
Crée une fonction TypeScript qui calcule la somme d'un tableau
```

Copilot devrait **automatiquement appliquer** les conventions TypeScript définies dans les instructions !

### 5️⃣ Tester un Prompt (1 minute)

**Dans le Chat**, taper :
```
/generate-tests
```

Vous devriez voir le prompt "Génération de Tests" apparaître dans la liste.

**Sélectionner du code** et lancer `/generate-tests` → Copilot génère les tests !

### 6️⃣ Tester un Chat Mode (1 minute)

**Changer de mode** :
1. Cliquer sur le sélecteur de mode (Agent par défaut)
2. Choisir "Architect" ou "Planner"

**Poser une question d'architecture** :
```
Comment structurer une API REST avec authentification JWT ?
```

Le mode Architect répondra avec une proposition d'architecture détaillée !

### 7️⃣ Serveurs MCP (Optionnel - 2 minutes)

**Si vous voulez les serveurs MCP** :

```bash
# Copier et configurer l'environnement
cp .env.example .env
# Éditer .env avec vos tokens

# Démarrer les services
docker-compose up -d

# Vérifier que les services tournent
docker-compose ps
```

**Dans VS Code** :
1. Ouvrir le Chat en mode Agent
2. Cliquer sur l'icône "Tools"
3. Vous devriez voir les tools MCP disponibles !

## 🎯 Cas d'Usage Rapides

### Générer des Tests

```typescript
// Sélectionner cette fonction
export function calculateDiscount(price: number, percent: number): number {
  return price * (1 - percent / 100);
}

// Dans le Chat : /generate-tests
```

### Revue de Code

```typescript
// Sélectionner le code à réviser
// Dans le Chat : /code-review
```

### Refactoring

```typescript
// Sélectionner le code à refactorer
// Dans le Chat : /refactor-code
```

### Architecture

```
// Passer en mode Architect
// Demander : "Comment organiser une application React avec Redux ?"
```

### Planification

```
// Passer en mode Planner
// Demander : "Crée un plan pour implémenter l'authentification OAuth"
```

## 🐛 Dépannage

### Les instructions ne s'appliquent pas

**Vérifier** :
```json
// Dans .vscode/settings.json
"github.copilot.chat.codeGeneration.useInstructionFiles": true
```

**Redémarrer VS Code** après modification.

### Les prompts n'apparaissent pas

**Vérifier** :
```json
// Dans .vscode/settings.json
"chat.promptFiles": true
```

**Utiliser la commande** :
`Chat: Configure Prompt Files` pour voir la liste.

### Les chat modes ne sont pas visibles

Les chat modes sont **expérimentaux** dans certaines versions.

**Vérifier la version** de VS Code (1.101+) et de l'extension Copilot.

### Les serveurs MCP ne démarrent pas

```bash
# Vérifier les logs
docker-compose logs

# Vérifier les variables d'environnement
cat .env

# Recréer les conteneurs
docker-compose down
docker-compose up -d --force-recreate
```

## 🎓 Prochaines Étapes

Maintenant que tout fonctionne :

1. **Personnaliser** les instructions pour votre projet
2. **Créer** vos propres prompts pour vos tâches répétitives
3. **Adapter** les chat modes à vos besoins
4. **Explorer** les serveurs MCP disponibles
5. **Contribuer** en partageant vos customizations !

## 📚 Documentation Complète

Voir [README.md](README.md) pour la documentation complète.

## 💡 Astuces

- **Raccourci Chat** : `Ctrl+Alt+I` (toujours à portée de main)
- **Inline Suggestions** : `Tab` pour accepter, `Esc` pour rejeter
- **Prompt rapide** : Taper `/` dans le chat pour voir tous les prompts
- **Context** : Utiliser `#file` ou `#selection` pour ajouter du contexte
- **Tools** : En mode Agent, cliquer sur l'icône Tools pour sélectionner

---

**Bon coding avec Copilot ! 🚀**
