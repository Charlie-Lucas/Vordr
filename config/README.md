# Configuration

Ce dossier centralise toute la configuration du framework Vordr.

## Structure

```text
config/
├── env/                 # Variables d'environnement
│   ├── .env.example
│   ├── .env.dev.example
│   └── .env.prod.example
├── mcp.json             # Configuration Model Context Protocol
├── eslint/              # Configurations ESLint partagées
│   ├── base.js
│   └── typescript.js
├── prettier/            # Configuration Prettier
│   ├── .prettierrc.json
│   └── .prettierignore
└── typescript/          # Configuration TypeScript
    └── tsconfig.base.json
```

## Variables d'Environnement

Copiez `.env.example` à la racine du projet :

```bash
cp config/env/.env.example .env
```

Puis éditez `.env` avec vos valeurs.

### Variables Principales

- `GITHUB_TOKEN` : Token GitHub pour le serveur MCP
- `DATABASE_URL` : Chaîne de connexion à la base de données
- `OPENAI_API_KEY` : Clé API OpenAI (optionnel)

## Configuration MCP

Le fichier `mcp.json` définit les serveurs MCP disponibles.

**Important** : Après modification de `mcp.json`, redémarrer VS Code pour appliquer les changements.

## ESLint

Configurations ESLint réutilisables :

- **base.js** : Configuration de base pour JavaScript/Node.js
- **typescript.js** : Configuration pour TypeScript

### Utiliser dans votre projet

Créez un `.eslintrc.js` à la racine :

```javascript
module.exports = {
  extends: ['./config/eslint/typescript.js'],
  // Vos règles personnalisées...
};
```

## Prettier

Configuration centralisée du formatage de code.

Des symlinks sont créés à la racine pour compatibilité :
- `.prettierrc.json` → `config/prettier/.prettierrc.json`
- `.prettierignore` → `config/prettier/.prettierignore`

## TypeScript

`tsconfig.base.json` fournit une configuration TypeScript de base.

### Utiliser dans votre projet

Créez un `tsconfig.json` à la racine :

```json
{
  "extends": "./config/typescript/tsconfig.base.json",
  "compilerOptions": {
    // Vos options personnalisées...
  }
}
```

## Personnalisation

1. **Ajouter des configs** : Créer de nouveaux fichiers dans les sous-dossiers
2. **Variables d'env** : Ajouter dans `.env.example`
3. **Serveurs MCP** : Modifier `mcp.json`
