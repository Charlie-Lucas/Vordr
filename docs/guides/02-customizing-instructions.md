# Customizing Copilot Instructions

Guide complet pour personnaliser les instructions contextuelles de GitHub Copilot.

## Qu'est-ce qu'une Instruction Contextuelle ?

Les **instructions contextuelles** dans `.github/instructions/` s'appliquent **automatiquement** selon le fichier ouvert dans VS Code.

**Avantages** :

- ✅ Pas besoin de répéter les conventions dans chaque prompt
- ✅ Cohérence automatique du code généré
- ✅ Standards d'équipe appliqués sans effort
- ✅ Personnalisable par langage, framework, ou type de fichier

## Structure d'une Instruction

### Frontmatter (Métadonnées)

Chaque instruction commence par un frontmatter YAML :

```markdown
---
applyTo: "**/*.ts,**/*.tsx"
description: "TypeScript coding standards and best practices"
---
```

**Champs obligatoires** :

- `applyTo` : Pattern glob des fichiers concernés
- `description` : Description courte de l'instruction

### Corps (Instructions Markdown)

Après le frontmatter, écrivez vos instructions en **Markdown standard** :

```markdown
# TypeScript Instructions

## Conventions de Nommage

- Fonctions : `camelCase`
- Classes : `PascalCase`
- Constantes : `UPPER_SNAKE_CASE`

## Standards de Code

Toujours typer explicitement les fonctions publiques :

\`\`\`typescript
// ✅ Bon
export function calculateTotal(items: Item[]): number {
  return items.reduce((sum, item) => sum + item.price, 0);
}

// ❌ Mauvais
export function calculateTotal(items) {
  return items.reduce((sum, item) => sum + item.price, 0);
}
\`\`\`
```

## Pattern Glob (`applyTo`)

### Exemples Courants

```yaml
# Un seul type de fichier
applyTo: "**/*.py"

# Plusieurs extensions
applyTo: "**/*.ts,**/*.tsx"

# Dossier spécifique
applyTo: "src/components/**/*.tsx"

# Tous les fichiers de test
applyTo: "**/*.test.ts,**/*.spec.ts"

# Combinaison complexe
applyTo: "src/**/*.{ts,tsx},tests/**/*.test.ts"
```

### Patterns Avancés

- `**` : N'importe quel sous-dossier
- `*` : N'importe quel nom de fichier
- `{a,b}` : Alternative (a ou b)
- `!pattern` : Exclusion (non supporté dans `applyTo`)

## Instructions par Langage

### TypeScript/JavaScript

**Fichier** : `.github/instructions/typescript.instructions.md`

```markdown
---
applyTo: "**/*.ts,**/*.tsx,**/*.js,**/*.jsx"
description: "TypeScript/JavaScript best practices"
---

# TypeScript Instructions

## Type Safety

- Utiliser `strict: true` dans tsconfig.json
- Éviter `any`, préférer `unknown`
- Typer explicitement les API publiques

## Patterns Recommandés

### Interfaces vs Types

Préférer **interfaces** pour les objets :

\`\`\`typescript
interface User {
  id: string;
  name: string;
  email: string;
}
\`\`\`

Utiliser **types** pour les unions/intersections :

\`\`\`typescript
type Status = "pending" | "active" | "disabled";
type UserWithStatus = User & { status: Status };
\`\`\`
```

### Python

**Fichier** : `.github/instructions/python.instructions.md`

```markdown
---
applyTo: "**/*.py"
description: "Python coding standards (PEP 8 + type hints)"
---

# Python Instructions

## Style Guide

Suivre **PEP 8** avec type hints modernes :

\`\`\`python
from typing import List, Optional

def find_user_by_id(
    user_id: str,
    users: List[dict]
) -> Optional[dict]:
    """Trouve un utilisateur par son ID.

    Args:
        user_id: Identifiant de l'utilisateur
        users: Liste des utilisateurs

    Returns:
        Dictionnaire utilisateur ou None si non trouvé
    """
    return next((u for u in users if u["id"] == user_id), None)
\`\`\`

## Docstrings

Utiliser le format **Google Style** :

\`\`\`python
def function(arg1: int, arg2: str) -> bool:
    """Courte description.

    Description détaillée optionnelle.

    Args:
        arg1: Description du premier argument
        arg2: Description du deuxième argument

    Returns:
        Description de la valeur de retour

    Raises:
        ValueError: Quand arg1 est négatif
    """
\`\`\`
```

## Instructions par Contexte

### Tests

**Fichier** : `.github/instructions/testing.instructions.md`

```markdown
---
applyTo: "**/*.test.ts,**/*.spec.ts,**/test_*.py"
description: "Testing best practices and patterns"
---

# Testing Instructions

## Structure AAA

Suivre le pattern **Arrange-Act-Assert** :

\`\`\`typescript
describe("calculateTotal", () => {
  it("should sum item prices correctly", () => {
    // Arrange
    const items = [
      { name: "Item 1", price: 10 },
      { name: "Item 2", price: 20 }
    ];

    // Act
    const total = calculateTotal(items);

    // Assert
    expect(total).toBe(30);
  });
});
\`\`\`

## Nommage des Tests

- Utiliser `it("should ...")` pour les comportements
- Décrire le scénario, pas l'implémentation
- Un test = un seul aspect

### Exemples

✅ **Bon** :
```typescript
it("should return null when user is not found")
```

❌ **Mauvais** :
```typescript
it("tests findUserById function")
```
```

### API/Services

**Fichier** : `.github/instructions/api.instructions.md`

```markdown
---
applyTo: "src/api/**/*.ts,src/services/**/*.ts"
description: "API and service layer conventions"
---

# API Instructions

## Gestion des Erreurs

Utiliser des classes d'erreur personnalisées :

\`\`\`typescript
export class NotFoundError extends Error {
  constructor(resource: string, id: string) {
    super(\`\${resource} with id \${id} not found\`);
    this.name = "NotFoundError";
  }
}

export class ValidationError extends Error {
  constructor(field: string, message: string) {
    super(\`Validation failed for \${field}: \${message}\`);
    this.name = "ValidationError";
  }
}
\`\`\`

## Réponses API

Standardiser le format des réponses :

\`\`\`typescript
interface ApiResponse<T> {
  data?: T;
  error?: {
    code: string;
    message: string;
  };
  meta?: {
    page?: number;
    total?: number;
  };
}
\`\`\`
```

## Instructions par Framework

### React

**Fichier** : `.github/instructions/react.instructions.md`

```markdown
---
applyTo: "src/components/**/*.tsx,src/pages/**/*.tsx"
description: "React component best practices"
---

# React Instructions

## Structure des Composants

\`\`\`typescript
import { useState, useEffect } from "react";

interface UserCardProps {
  userId: string;
  onUserClick?: (userId: string) => void;
}

export function UserCard({ userId, onUserClick }: UserCardProps) {
  const [user, setUser] = useState<User | null>(null);

  useEffect(() => {
    fetchUser(userId).then(setUser);
  }, [userId]);

  if (!user) return <div>Loading...</div>;

  return (
    <div onClick={() => onUserClick?.(userId)}>
      <h2>{user.name}</h2>
      <p>{user.email}</p>
    </div>
  );
}
\`\`\`

## Hooks Personnalisés

Préfixer avec `use` :

\`\`\`typescript
function useUser(userId: string) {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    fetchUser(userId)
      .then(setUser)
      .finally(() => setLoading(false));
  }, [userId]);

  return { user, loading };
}
\`\`\`
```

## Exemples Avancés

### Instructions avec Exemples de Code du Projet

```markdown
---
applyTo: "src/models/**/*.ts"
description: "Data model conventions based on existing User model"
---

# Data Models Instructions

## Base Pattern

Suivre le pattern établi dans `src/models/user.ts` :

\`\`\`typescript
export interface User {
  id: string;
  createdAt: Date;
  updatedAt: Date;
  // ... specific fields
}

export interface CreateUserInput {
  // ... fields without id, dates
}

export interface UpdateUserInput {
  // ... partial fields
}
\`\`\`

## Validation

Utiliser Zod pour la validation runtime :

\`\`\`typescript
import { z } from "zod";

export const UserSchema = z.object({
  id: z.string().uuid(),
  name: z.string().min(1),
  email: z.string().email(),
});

export type User = z.infer<typeof UserSchema>;
\`\`\`
```

### Instructions Référençant d'Autres Fichiers

```markdown
---
applyTo: "src/utils/**/*.ts"
description: "Utility functions following project patterns"
---

# Utility Functions Instructions

## Standards

Voir `src/utils/validation.ts` pour le pattern de validation.
Voir `src/utils/formatting.ts` pour le pattern de formatage.

## Règles

1. Une fonction = une responsabilité
2. Fonctions pures quand possible
3. Tests obligatoires (voir `tests/utils/`)
4. Documentation JSDoc complète

## Exemple

\`\`\`typescript
/**
 * Valide un format d'email
 *
 * @param email - Email à valider
 * @returns true si valide, false sinon
 *
 * @example
 * validateEmail("test@example.com") // => true
 * validateEmail("invalid") // => false
 */
export function validateEmail(email: string): boolean {
  const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return regex.test(email);
}
\`\`\`
```

## Conseils pour de Bonnes Instructions

### ✅ À Faire

- **Soyez spécifique** : Exemples concrets > descriptions abstraites
- **Montrez le bon ET le mauvais** : Utilisez ✅/❌ pour clarifier
- **Référencez le code existant** : Pointez vers des exemples réels
- **Restez concis** : Instructions de 100-300 lignes max
- **Testez régulièrement** : Vérifiez que Copilot applique les règles

### ❌ À Éviter

- Instructions trop longues (>500 lignes)
- Contradictions entre instructions différentes
- Règles trop strictes qui ralentissent Copilot
- Exemples obsolètes ou irréalistes

## Ordre de Priorité des Instructions

Quand plusieurs instructions s'appliquent :

1. **Plus spécifique gagne** : `src/api/**/*.ts` > `**/*.ts`
2. **Ordre alphabétique** : En cas d'égalité de spécificité
3. **Dernière règle** : Si conflit direct, dernière instruction lue

## Validation et Debug

### Vérifier qu'une Instruction s'Applique

1. Ouvrir un fichier concerné
2. Ouvrir Copilot Chat
3. Demander : "Quelles instructions s'appliquent à ce fichier ?"

### Tester une Instruction

Créer un test simple :

```typescript
// Fichier: test-instruction.ts
// Demander à Copilot : "Créer une fonction qui valide un email"
// Vérifier que le code généré suit vos conventions
```

## Exemples de Projets Réels

### Projet Full-Stack TypeScript

```
.github/instructions/
├── typescript.instructions.md       (tous .ts, .tsx)
├── react.instructions.md           (src/components/**/*.tsx)
├── api.instructions.md             (src/api/**/*.ts)
├── database.instructions.md        (src/db/**/*.ts)
└── testing.instructions.md         (tous tests)
```

### Projet Python Data Science

```
.github/instructions/
├── python.instructions.md          (tous .py)
├── notebook.instructions.md        (tous .ipynb)
├── data-processing.instructions.md (src/processing/**/*.py)
└── ml-models.instructions.md       (src/models/**/*.py)
```

## Ressources

- [VS Code Custom Instructions Docs](https://code.visualstudio.com/docs/copilot/copilot-customization)
- [Glob Pattern Reference](https://github.com/isaacs/node-glob#glob-primer)
- Exemples dans ce projet : `.github/instructions/`

## Prochaines Étapes

- [Créer des Prompts Slash](./03-creating-prompts.md)
- [Créer des Chat Modes](./04-creating-chatmodes.md)
