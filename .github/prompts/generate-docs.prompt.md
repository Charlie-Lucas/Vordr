---
description: "Génère une documentation complète pour le code sélectionné"
mode: "agent"
tools: ["codebase"]
---

# Génération de Documentation

Générez une documentation complète, claire et professionnelle pour le code fourni.

## Types de Documentation

### 1. Documentation de Code (Inline)
- Docstrings/JSDoc pour fonctions et classes publiques
- Commentaires pour la logique complexe
- Annotations de type quand applicable

### 2. Documentation API
- Description de chaque endpoint/fonction publique
- Paramètres d'entrée avec types et exemples
- Valeurs de retour
- Erreurs possibles
- Exemples d'utilisation

### 3. README
- Vue d'ensemble du module/composant
- Installation et configuration
- Exemples d'usage courants
- Diagrammes si pertinent

## Format par Langage

### TypeScript/JavaScript (JSDoc)
```typescript
/**
 * Calcule le prix total avec taxes et remises appliquées.
 *
 * @param basePrice - Le prix de base avant taxes et remises
 * @param taxRate - Le taux de taxe (0.20 pour 20%)
 * @param discountPercent - Le pourcentage de remise (optionnel)
 * @returns Le prix final après application des taxes et remises
 * @throws {ValidationError} Si le prix de base est négatif
 *
 * @example
 * ```typescript
 * const total = calculateTotal(100, 0.20, 10);
 * // Returns: 108 (100 - 10% + 20% tax)
 * ```
 */
export function calculateTotal(
  basePrice: number,
  taxRate: number,
  discountPercent?: number
): number {
  // Implementation...
}
```

### Python (Google Style)
```python
def process_user_data(
    user_id: str,
    include_history: bool = False
) -> UserData:
    """
    Traite et enrichit les données d'un utilisateur.

    Récupère les informations utilisateur de la base de données,
    les valide et les enrichit avec des métadonnées.

    Args:
        user_id: L'identifiant unique de l'utilisateur
        include_history: Si True, inclut l'historique des actions
            de l'utilisateur (défaut: False)

    Returns:
        Un objet UserData contenant toutes les informations
        utilisateur traitées et enrichies

    Raises:
        UserNotFoundError: Si l'utilisateur n'existe pas
        DatabaseError: En cas d'erreur de connexion à la DB

    Example:
        >>> user = process_user_data("usr_123", include_history=True)
        >>> print(user.name)
        'John Doe'

    Note:
        Cette fonction met en cache les résultats pendant 5 minutes
        pour améliorer les performances.
    """
    # Implementation...
```

## Contenu à Documenter

### Pour les Fonctions
1. **Description** : Que fait la fonction (pas comment)
2. **Paramètres** : Tous les paramètres avec leur type et description
3. **Retour** : Ce que la fonction retourne
4. **Exceptions** : Toutes les erreurs qui peuvent être levées
5. **Exemples** : Au moins un exemple d'utilisation
6. **Notes** : Comportements spéciaux, limitations, considérations de performance

### Pour les Classes
1. **Description** : Responsabilité de la classe
2. **Attributs** : Propriétés publiques et leur signification
3. **Méthodes** : Documentation de chaque méthode publique
4. **Exemples** : Scénarios d'utilisation typiques
5. **Relations** : Dépendances et interactions avec d'autres classes

### Pour les Modules
1. **Vue d'ensemble** : Purpose et responsabilité du module
2. **Exports** : Liste des exports publics avec descriptions courtes
3. **Usage** : Comment importer et utiliser le module
4. **Configuration** : Variables d'environnement ou configuration requise
5. **Exemples** : Cas d'usage complets

## Bonnes Pratiques

1. **Être Concis** : Documentation claire sans verbosité inutile
2. **Être Précis** : Éviter les descriptions vagues
3. **Inclure des Exemples** : Le code parle mieux que les mots
4. **Maintenir à Jour** : La documentation doit refléter le code actuel
5. **Utiliser un Langage Simple** : Éviter le jargon quand possible
6. **Documenter les Cas Limites** : Comportements non évidents
7. **Expliquer le Pourquoi** : Pas juste le quoi, mais pourquoi c'est fait ainsi

## Anti-Patterns à Éviter

❌ **Documentation Évidente** :
```typescript
// Retourne le nom de l'utilisateur
function getUserName() { ... }
```

❌ **Documentation Obsolète** :
```typescript
// Envoie un email (NOTE: Cette fonction n'envoie plus d'emails!)
function notifyUser() { ... }
```

❌ **Documentation Vague** :
```typescript
// Fait des trucs avec les données
function processData() { ... }
```

## Sortie Attendue

Générer :
1. Docstrings/JSDoc pour toutes les fonctions et classes publiques
2. Commentaires inline pour la logique complexe
3. Un README.md si c'est un module/package complet
4. Des exemples d'utilisation pratiques

## Variables d'Entrée

- `${selection}` : Le code à documenter
- `${file}` : Le fichier source
- `${fileBasename}` : Nom du fichier

Analysez le code fourni et générez la documentation appropriée en suivant les standards du langage détecté.
