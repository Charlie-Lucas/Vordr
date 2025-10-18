# Frontend - Vordr

Interface utilisateur pour génération et visualisation 3D de modèles robotiques.

## Stack (à configurer)

- **Vite** - Build tool rapide
- **Nuxt 3** - Framework Vue full-stack
- **Vue 3** - Framework UI avec Composition API
- **TypeScript** - Typage statique
- **Three.js** - Visualisation 3D
- **Tailwind CSS** - Styling utility-first

## Setup (à venir)

```bash
cd frontend

# Installation
npm install

# Development server
npm run dev

# Build production
npm run build

# Preview production
npm run preview
```

## Features Prévues

1. **Génération de Modèles**
   - Formulaire configuration paramètres
   - Validation temps réel
   - Preview paramètres

2. **Visualisation 3D**
   - Viewer Three.js interactif
   - Rotation, zoom, pan
   - Affichage multi-angles

3. **Export**
   - Sélection format (STL/STEP/URDF)
   - Download direct
   - Historique exports

4. **Gestion Modèles**
   - Liste avec pagination
   - Filtres et recherche
   - Détails modèle

## Architecture Prévue

```
frontend/
├── src/
│   ├── components/
│   │   ├── ModelForm.vue
│   │   ├── ModelViewer3D.vue
│   │   ├── ModelList.vue
│   │   └── ExportDialog.vue
│   ├── composables/
│   │   ├── useModelsAPI.ts
│   │   ├── use3DViewer.ts
│   │   └── useModelExport.ts
│   ├── pages/
│   │   ├── index.vue
│   │   ├── models/
│   │   │   ├── new.vue
│   │   │   └── [id].vue
│   ├── types/
│   └── utils/
├── public/
├── package.json
└── README.md
```

## API Integration

Se connecte à l'API backend sur `http://localhost:8000/api`

## Development

Voir `../.infrastructure/` pour configuration Docker.
