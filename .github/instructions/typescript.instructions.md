---
applyTo: "**/*.ts,**/*.tsx"
description: "Instructions TypeScript et React pour ce projet"
---

# Standards TypeScript

Appliquer les [directives de code générales](../copilot-instructions.md) à tout le code TypeScript.

## Configuration TypeScript

- Utiliser le mode strict : `"strict": true`
- Activer les imports explicites
- Privilégier les types explicites sur l'inférence de type pour les APIs publiques
- Utiliser `unknown` plutôt que `any` quand le type est vraiment inconnu

## Bonnes Pratiques TypeScript

### Typage
- Définir des interfaces pour les structures de données
- Utiliser des types union pour les valeurs limitées : `type Status = 'pending' | 'completed' | 'failed'`
- Préférer `interface` pour les objets extensibles, `type` pour les unions/intersections
- Utiliser les génériques pour le code réutilisable

### Imports et Exports
- Organiser les imports par catégorie (externes, internes, relatifs)
- Utiliser les named exports plutôt que default exports
- Éviter les imports circulaires

### Programmation Fonctionnelle
- Privilégier les fonctions pures
- Utiliser `const` par défaut, `let` uniquement si nécessaire
- Préférer les méthodes de tableaux immutables : `map`, `filter`, `reduce`
- Utiliser optional chaining (`?.`) et nullish coalescing (`??`)

## React (si applicable)

### Composants
- Utiliser des composants fonctionnels avec hooks
- Déclarer le type des props avec une interface : `interface ButtonProps { ... }`
- Utiliser `React.FC<Props>` ou la signature de fonction standard
- Garder les composants petits et focalisés

### Hooks
- Respecter les règles des hooks (pas de hooks conditionnels)
- Mémoriser les callbacks avec `useCallback` si passés à des composants optimisés
- Mémoriser les valeurs calculées coûteuses avec `useMemo`
- Créer des hooks personnalisés pour la logique réutilisable

### État et Props
- Déstructurer les props au début du composant
- Utiliser l'état local uniquement quand nécessaire
- Remonter l'état partagé au niveau approprié
- Préférer la composition à l'héritage

### Styles
- Utiliser CSS Modules ou styled-components selon la configuration du projet
- Nommer les classes avec des noms descriptifs
- Éviter les styles inline sauf pour les valeurs dynamiques

## Tests

- Écrire des tests pour les fonctions utilitaires complexes
- Tester les cas limites et les erreurs
- Utiliser Jest et React Testing Library pour les tests React
- Privilégier les tests d'intégration aux tests unitaires isolés

## Exemples

### Interface vs Type
```typescript
// Interface - pour les objets extensibles
interface User {
  id: string;
  name: string;
  email: string;
}

// Type - pour les unions/intersections
type Status = 'pending' | 'approved' | 'rejected';
type UserWithStatus = User & { status: Status };
```

### Composant React Typé
```typescript
interface ButtonProps {
  label: string;
  onClick: () => void;
  variant?: 'primary' | 'secondary';
  disabled?: boolean;
}

export const Button: React.FC<ButtonProps> = ({ 
  label, 
  onClick, 
  variant = 'primary',
  disabled = false 
}) => {
  return (
    <button 
      className={`btn btn-${variant}`}
      onClick={onClick}
      disabled={disabled}
    >
      {label}
    </button>
  );
};
```
