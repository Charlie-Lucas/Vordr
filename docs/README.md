# Index de la Documentation d'Architecture

Cette documentation définit l'architecture complète du framework Vordr.

## Architecture Decision Records (ADR)

Les ADR documentent les décisions architecturales majeures et leurs justifications.

### [ADR-001 : Vision et Philosophie du Projet](./architecture/001-project-vision.md)

Définit ce qu'est Vordr : un framework d'outillage Copilot/VS Code, pas une application.

**Points clés** :
- Vordr est un starter kit de configuration
- Pas de code applicatif, uniquement de l'outillage
- Personnalisable par design
- Documentation comme code

### [ADR-002 : Organisation des Dossiers](./architecture/002-folder-structure.md)

Définit la structure complète du projet et la justification de chaque dossier.

**Points clés** :
- `.infrastructure/` pour tout ce qui est Docker/K8s
- `.github/` et `.vscode/` pour la configuration (cœur du framework)
- `mcp-servers/` pour les serveurs MCP personnalisables
- `config/` pour la configuration centralisée
- Pas de `src/` à la racine

### [ADR-003 : Serveurs MCP - Rôle et Personnalisation](./architecture/003-mcp-servers.md)

Définit comment les serveurs MCP sont structurés et personnalisés.

**Points clés** :
- Les serveurs MCP sont des starters, pas des exemples
- Sécurisés par défaut (moindre privilège)
- Points de personnalisation clairement marqués
- Documentation détaillée pour chaque serveur

## Guides d'Utilisation

### [Guide de Migration](./guides/migration-plan.md)

Plan détaillé pour migrer la structure actuelle vers la nouvelle architecture.

**Contenu** :
- Plan phase par phase
- Scripts de migration
- Checklist de validation
- Troubleshooting

## Utilisation de cette Documentation

### Pour les Contributeurs

1. **Lire d'abord** ADR-001 pour comprendre la vision
2. **Consulter** ADR-002 avant de créer de nouveaux fichiers
3. **Suivre** ADR-003 pour tout ce qui concerne MCP

### Pour les Utilisateurs du Framework

1. **Commencer par** le [README.md principal](../README.md)
2. **Suivre** le [QUICKSTART.md](../QUICKSTART.md)
3. **Personnaliser** selon les guides d'utilisation

### Pour Implémenter l'Architecture

Utiliser le **prompt dédié** : [architecture-implementation.prompt.md](../.github/prompts/architecture-implementation.prompt.md)

Ce prompt est conçu pour être utilisé par l'agent Planner et contient toutes les instructions pour implémenter l'architecture documentée.

## Révisions

| Version | Date | Description |
|---------|------|-------------|
| 1.0 | 2025-10-17 | Création initiale de la documentation |

## Questions Fréquentes

### Pourquoi pas de dossier `src/` ?

Vordr est un framework d'outillage, pas une application. Le dossier `src/` implique qu'il y a du code applicatif, ce qui n'est pas le cas. Les utilisateurs créent leur propre structure applicative.

### Pourquoi `.infrastructure/` avec un point ?

Le préfixe `.` indique que c'est un composant de base/infrastructure du framework, similaire à `.github/` ou `.vscode/`.

### Les serveurs MCP sont-ils des exemples ?

Non, ce sont des **starters fonctionnels** destinés à être personnalisés pour le contexte spécifique du projet. Ce ne sont pas des exemples figés à copier ailleurs.

### Comment contribuer à cette documentation ?

1. Créer une branche
2. Modifier/ajouter des ADR selon le template
3. Soumettre une PR avec justification
4. Discussion et validation par l'équipe

---

**Cette documentation est vivante et évolue avec le projet.**
