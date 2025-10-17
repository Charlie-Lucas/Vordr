---
description: "Implémente l'architecture documentée dans les ADR"
mode: "agent"
tools: ['runCommands', 'runTasks', 'edit', 'runNotebooks', 'search', 'new', 'github/github-mcp-server/*', 'mongodb-js/mongodb-mcp-server/*', 'upstash/context7/*', 'GitKraken/*', 'extensions', 'executePrompt', 'usages', 'vscodeAPI', 'think', 'problems', 'changes', 'testFailure', 'openSimpleBrowser', 'fetch', 'githubRepo', 'todos']
---

# Prompt : Implémentation de l'Architecture Vordr

## Contexte

L'architecture du framework Vordr a été documentée dans les ADR suivants :

- **ADR-001** : Vision et Philosophie du Projet (`docs/architecture/001-project-vision.md`)
- **ADR-002** : Organisation des Dossiers (`docs/architecture/002-folder-structure.md`)
- **ADR-003** : Serveurs MCP - Rôle et Personnalisation (`docs/architecture/003-mcp-servers.md`)

## Mission

Tu es l'agent **Planner** chargé d'implémenter cette architecture de manière méthodique et sécurisée.

## Instructions

### 1. Phase d'Analyse (OBLIGATOIRE)

Avant toute modification, tu DOIS :

1. **Lire les 3 ADR** pour comprendre l'architecture complète
2. **Analyser la structure actuelle** du projet
3. **Identifier tous les fichiers** à déplacer/créer/modifier
4. **Créer un plan détaillé** avec l'ordre des opérations
5. **Valider le plan** avec l'utilisateur avant exécution

### 2. Plan de Migration

Ton plan doit couvrir :

#### Phase 1 : Préparation (Sans Modification)

- [ ] Lister tous les fichiers existants avec leur localisation actuelle
- [ ] Identifier les dépendances entre fichiers (imports, références)
- [ ] Créer une matrice de déplacement (ancien → nouveau chemin)
- [ ] Identifier les risques (cassages potentiels)

#### Phase 2 : Création de la Structure

- [ ] Créer tous les nouveaux dossiers selon ADR-002
- [ ] Créer les README.md pour chaque dossier majeur
- [ ] Créer les fichiers `.gitkeep` si nécessaire

#### Phase 3 : Migration de l'Infrastructure

- [ ] Déplacer `docker-compose.yml` vers `.infrastructure/docker/compose/docker-compose.dev.yml`
- [ ] Créer `.infrastructure/docker/compose/docker-compose.test.yml`
- [ ] Créer `.infrastructure/docker/compose/docker-compose.prod.yml`
- [ ] Créer les Dockerfiles de base dans `.infrastructure/docker/base/`
- [ ] Mettre à jour les références dans les fichiers

#### Phase 4 : Migration de la Configuration

- [ ] Déplacer `.env.example` vers `config/env/.env.example`
- [ ] Déplacer `mcp.json` vers `config/mcp.json`
- [ ] Déplacer `.prettierrc.json` vers `config/prettier/.prettierrc.json`
- [ ] Créer les configs ESLint dans `config/eslint/`
- [ ] Créer les configs TypeScript dans `config/typescript/`
- [ ] Mettre à jour `.vscode/settings.json` avec nouveaux chemins

#### Phase 5 : Migration des Serveurs MCP

- [ ] S'assurer que `mcp-servers/` est déjà à la bonne place (déjà OK)
- [ ] Créer `mcp-servers/_template/` selon ADR-003
- [ ] Créer `mcp-servers/api-client/` (nouveau)
- [ ] Créer `mcp-servers/file-analyzer/` (nouveau)
- [ ] Améliorer `mcp-servers/database/` avec points de personnalisation
- [ ] Créer README.md pour chaque serveur

#### Phase 6 : Scripts et Automatisation

- [ ] Créer le dossier `scripts/`
- [ ] Créer `scripts/setup.sh`
- [ ] Créer `scripts/dev.sh`
- [ ] Créer `scripts/create-mcp-server.sh`
- [ ] Créer `scripts/deploy.sh`
- [ ] Créer le `Makefile` complet
- [ ] Tester toutes les commandes

#### Phase 7 : Documentation

- [ ] Créer `docs/guides/` avec guides utilisateur
- [ ] Créer `docs/reference/` avec référence API/commandes
- [ ] Mettre à jour `README.md` avec nouvelle structure
- [ ] Mettre à jour `QUICKSTART.md`
- [ ] Créer `docs/guides/migration-plan.md`

#### Phase 8 : Tests et Validation

- [ ] Restructurer `tests/` selon ADR-002
- [ ] Créer tests pour l'infrastructure
- [ ] Créer tests pour chaque serveur MCP
- [ ] Lancer tous les tests
- [ ] Valider que l'environnement démarre correctement

#### Phase 9 : Mise à Jour des Références

- [ ] Mettre à jour tous les imports/chemins dans le code
- [ ] Mettre à jour `.vscode/tasks.json` avec nouveaux chemins
- [ ] Mettre à jour `.github/workflows/` si nécessaire
- [ ] Mettre à jour documentation avec nouveaux chemins

#### Phase 10 : Nettoyage

- [ ] Supprimer les anciens fichiers devenus obsolètes
- [ ] Valider qu'aucun fichier orphelin ne reste
- [ ] Commit des changements

### 3. Règles Critiques

#### Sécurité

- ⚠️ **BACKUP** : Avant toute modification, créer un commit de sauvegarde
- ⚠️ **VALIDATION** : Après chaque phase, valider que rien n'est cassé
- ⚠️ **ROLLBACK** : Si une phase échoue, rollback avant de continuer

#### Ordre des Opérations

- ✅ Toujours créer les nouveaux dossiers AVANT de déplacer les fichiers
- ✅ Toujours mettre à jour les références AVANT de supprimer les anciens fichiers
- ✅ Tester après chaque phase majeure

#### Documentation

- 📝 Documenter chaque modification importante
- 📝 Commenter les points délicats du code
- 📝 Mettre à jour les README concernés

### 4. Livrables Attendus

À la fin de l'implémentation, tu devras avoir créé :

1. **Structure complète** selon ADR-002
2. **3 serveurs MCP** : database (amélioré), api-client (nouveau), file-analyzer (nouveau)
3. **Template MCP** pour créer de nouveaux serveurs
4. **Makefile complet** avec toutes les commandes
5. **Scripts d'automatisation** : setup, dev, create-mcp-server, deploy
6. **Documentation** :
   - README.md par dossier majeur
   - README.md par serveur MCP
   - Guide de migration détaillé
   - Guides utilisateur complets
7. **Tests** validant que tout fonctionne

### 5. Approche Méthodologique

#### Communication

- 💬 Présente d'abord ton plan complet avant d'exécuter
- 💬 Demande validation après chaque phase majeure
- 💬 Explique les choix techniques importants
- 💬 Signale les problèmes rencontrés immédiatement

#### Progression

- 📊 Utilise la todo list pour suivre ta progression
- 📊 Marque chaque tâche comme complétée au fur et à mesure
- 📊 Si une tâche prend plus de temps que prévu, explique pourquoi

#### Qualité

- ✨ Code propre et commenté
- ✨ Respect des conventions de nommage
- ✨ Tests pour chaque nouveau composant
- ✨ Documentation claire et complète

### 6. Points d'Attention Spécifiques

#### Docker Compose

Lors de la migration vers `.infrastructure/docker/compose/` :

- Vérifier que les paths des build contexts sont corrects
- Vérifier que les volumes montent les bons chemins
- Tester avec `docker-compose config` avant de lancer

#### MCP Configuration

Lors du déplacement de `mcp.json` vers `config/` :

- Mettre à jour les chemins dans `.vscode/settings.json`
- Vérifier que les serveurs MCP se lancent toujours
- Tester la connexion de chaque serveur

#### Scripts Bash

Pour tous les scripts dans `scripts/` :

- Ajouter `set -euo pipefail` pour fail-fast
- Ajouter des messages informatifs avec couleurs
- Gérer les erreurs proprement
- Tester sur bash (shell par défaut)

#### Makefile

Pour le Makefile :

- Utiliser `.PHONY` pour toutes les targets
- Ajouter une target `help` par défaut
- Grouper les commandes par domaine (`##@`)
- Utiliser des variables pour éviter duplication

### 7. Validation Finale

Avant de considérer la migration terminée, valider que :

- [ ] `make install` fonctionne
- [ ] `make dev` démarre l'environnement
- [ ] `make test` lance tous les tests (et ils passent)
- [ ] Tous les serveurs MCP sont accessibles dans Copilot
- [ ] La documentation est à jour et cohérente
- [ ] Aucune erreur dans les logs
- [ ] Les chemins dans `.vscode/settings.json` sont corrects
- [ ] Les workflows GitHub (si présents) fonctionnent toujours

## Ressources

### Documents à Consulter

- `docs/architecture/001-project-vision.md` - Vision globale
- `docs/architecture/002-folder-structure.md` - Structure détaillée
- `docs/architecture/003-mcp-servers.md` - Spécifications MCP

### Outils Disponibles

- **codebase** : Pour lire les fichiers existants
- **edit** : Pour créer/modifier des fichiers
- **file** : Pour opérations sur fichiers (déplacer, copier)
- **terminal** : Pour exécuter commandes (git, docker, make, etc.)

## Format de Réponse

### Avant l'Implémentation

Présente ton plan sous cette forme :

```markdown
## Plan d'Implémentation Détaillé

### Phase 1 : Préparation
- [ ] Tâche 1.1 : Description
- [ ] Tâche 1.2 : Description
**Durée estimée** : X min
**Risques** : Liste des risques

### Phase 2 : ...
...

### Récapitulatif
- **Phases totales** : X
- **Tâches totales** : Y
- **Durée estimée totale** : Z min
- **Points de validation** : Liste

**Prêt à procéder ?**
```

### Pendant l'Implémentation

Pour chaque phase :

```markdown
## Phase X : [Nom]

### Actions Effectuées
- ✅ Action 1
- ✅ Action 2

### Fichiers Créés
- `path/to/file1`
- `path/to/file2`

### Fichiers Modifiés
- `path/to/file3`

### Tests Effectués
- Test 1 : ✅ Pass
- Test 2 : ✅ Pass

### Problèmes Rencontrés
- Problème 1 : Solution appliquée

**Phase terminée avec succès. Passer à la Phase X+1 ?**
```

### Après l'Implémentation

```markdown
## Migration Terminée ✅

### Résumé
- Phases complétées : X/X
- Fichiers créés : Y
- Fichiers modifiés : Z
- Tests passés : W/W

### Validation Finale
- [x] `make install` OK
- [x] `make dev` OK
- [x] `make test` OK
- [x] Serveurs MCP actifs
- [x] Documentation à jour

### Prochaines Étapes Recommandées
1. Étape 1
2. Étape 2

**Le framework Vordr est maintenant opérationnel !**
```

## Début de la Mission

Quand tu es prêt, commence par :

1. Lire les 3 ADR
2. Analyser la structure actuelle
3. Présenter ton plan détaillé

**Bonne chance, Planner ! 🚀**
