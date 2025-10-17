# Serveurs MCP Intégrés à VS Code

## Serveurs Natifs

VS Code fournit nativement les serveurs MCP suivants via l'extension **GitKraken** :

### 🔧 Git Server

**Automatiquement disponible** - Accès aux opérations Git locales

**Tools disponibles** :
- `git_status` - État du dépôt
- `git_log` - Historique des commits
- `git_diff` - Différences entre commits
- `git_add` - Ajouter des fichiers au staging
- `git_commit` - Créer un commit
- `git_branch` - Gérer les branches
- `git_checkout` - Changer de branche
- `git_push` - Pousser vers remote
- `git_stash` - Mettre de côté des modifications

**Utilisation dans Copilot** :
```
@git Quel est le statut actuel du dépôt ?
@git Affiche les derniers commits
@git Crée une nouvelle branche feature/nouvelle-fonction
```

### 🐙 GitHub Server

**Automatiquement disponible** - Accès à l'API GitHub

**Tools disponibles** :
- `github_search_code` - Rechercher du code sur GitHub
- `github_search_repositories` - Rechercher des dépôts
- `github_search_issues` - Rechercher des issues
- `github_get_issue` - Obtenir détails d'une issue
- `github_create_issue` - Créer une issue
- `github_list_pull_requests` - Lister les PRs
- `github_get_pull_request` - Détails d'une PR
- `github_create_pull_request` - Créer une PR

**Utilisation dans Copilot** :
```
@github Recherche des repositories Python pour le machine learning
@github Liste les issues ouvertes dans ce projet
@github Crée une PR pour la branche actuelle
```

## Configuration

Ces serveurs sont **activés automatiquement** si :

1. ✅ Extension **GitHub Copilot** installée
2. ✅ Extension **GitKraken** installée (fournie avec VS Code)
3. ✅ Authentification GitHub active

**Vérifier dans VS Code** :
1. Command Palette (`Ctrl+Shift+P`)
2. "GitHub Copilot: Show MCP Servers"
3. Vérifier que `git` et `github` apparaissent dans la liste

## Pourquoi Pas de Serveur Git/GitHub Personnalisé ?

**Raisons** :
- ✅ **Intégration native** - Optimisé pour VS Code
- ✅ **Maintenance** - Mis à jour automatiquement
- ✅ **Performance** - Accès direct sans Docker
- ✅ **Sécurité** - Authentification gérée par VS Code
- ✅ **Pas de configuration** - Fonctionne immédiatement

## Serveurs MCP Personnalisés dans Vordr

Le framework Vordr se concentre sur les serveurs MCP qui **étendent** les capacités de Copilot au-delà de ce qui est fourni nativement :

### 1. Database Server

**Pourquoi personnalisé ?** 
- Accès à votre base de données PostgreSQL locale
- Requêtes SQL sécurisées (SELECT uniquement)
- Analyse de schéma

### 2. API Client Server

**Pourquoi personnalisé ?**
- Appels vers APIs externes spécifiques à votre projet
- Authentification personnalisée
- Rate limiting adapté à vos besoins

### 3. Vos Futurs Serveurs

**Cas d'usage** :
- Accès à des services internes (Redis, Elasticsearch, etc.)
- Intégration avec des outils métier
- Logique business spécifique

## Résumé

| Serveur | Fourni par | Configuration Requise |
|---------|------------|----------------------|
| **Git** | VS Code (GitKraken) | Aucune |
| **GitHub** | VS Code (GitKraken) | Token GitHub |
| **Database** | Vordr (personnalisé) | Docker + PostgreSQL |
| **API Client** | Vordr (personnalisé) | Docker + API externe |

**Principe** : Ne pas réinventer la roue, étendre ce qui manque.
