---
applyTo: "**/*.py"
description: "Instructions Python pour ce projet"
---

# Standards Python

Appliquer les [directives de code générales](../copilot-instructions.md) à tout le code Python.

## Style et Convention

- Suivre strictement PEP 8 pour le style de code
- Utiliser PEP 257 pour les docstrings
- Limiter les lignes à 88 caractères (Black formatter)
- Utiliser 4 espaces pour l'indentation

## Type Hints

- Utiliser les type hints pour toutes les signatures de fonctions publiques
- Importer les types depuis `typing` quand nécessaire
- Utiliser `Optional[T]` pour les valeurs qui peuvent être None
- Documenter les types complexes avec des TypeAlias

```python
from typing import Optional, List, Dict, TypeAlias

UserId: TypeAlias = str
UserData: TypeAlias = Dict[str, any]

def get_user(user_id: UserId) -> Optional[UserData]:
    """Récupère les données d'un utilisateur."""
    pass
```

## Structure du Code

### Organisation des Imports
```python
# 1. Standard library
import os
import sys
from pathlib import Path

# 2. Third-party packages
import numpy as np
import pandas as pd

# 3. Local imports
from .models import User
from .utils import validate_email
```

### Fonctions
- Une fonction = une responsabilité
- Documenter avec des docstrings (style Google ou NumPy)
- Retourner explicitement None si la fonction ne retourne rien d'utile
- Préférer les valeurs par défaut immutables

```python
def process_data(
    data: List[Dict[str, any]],
    filters: Optional[Dict[str, any]] = None,
    *,
    strict: bool = False
) -> List[Dict[str, any]]:
    """
    Traite les données avec des filtres optionnels.

    Args:
        data: Liste de dictionnaires à traiter
        filters: Filtres optionnels à appliquer
        strict: Si True, lève une exception en cas d'erreur

    Returns:
        Liste des données filtrées et traitées

    Raises:
        ValueError: Si les données sont invalides et strict=True
    """
    if filters is None:
        filters = {}
    # Implementation...
```

### Classes
- Utiliser `@dataclass` pour les classes de données simples
- Implémenter `__repr__` pour faciliter le débogage
- Utiliser des propriétés (`@property`) pour l'encapsulation
- Suivre le principe de responsabilité unique

```python
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Task:
    """Représente une tâche avec son état."""
    id: str
    title: str
    created_at: datetime
    completed: bool = False

    def complete(self) -> None:
        """Marque la tâche comme complétée."""
        self.completed = True
```

## Gestion des Erreurs

- Lever des exceptions spécifiques, pas `Exception` générique
- Créer des exceptions personnalisées si nécessaire
- Toujours nettoyer les ressources (utiliser context managers)

```python
class ValidationError(Exception):
    """Erreur de validation des données."""
    pass

def validate_user_data(data: Dict[str, any]) -> None:
    """Valide les données utilisateur."""
    if not data.get('email'):
        raise ValidationError("Email is required")
```

## Fichiers et Ressources

- Toujours utiliser des context managers pour les fichiers
- Utiliser `pathlib.Path` plutôt que des chaînes pour les chemins
- Fermer explicitement les connexions et ressources

```python
from pathlib import Path

def read_config(config_path: Path) -> Dict[str, any]:
    """Lit un fichier de configuration JSON."""
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)
```

## Tests

- Écrire des tests avec pytest
- Utiliser des fixtures pour les dépendances
- Nommer les tests de façon descriptive : `test_<function>_<scenario>_<expected>`
- Utiliser des assertions claires avec des messages

```python
import pytest

def test_validate_email_valid_format_returns_true():
    """Test que validate_email accepte un email valide."""
    assert validate_email("user@example.com") is True

def test_validate_email_invalid_format_raises_error():
    """Test que validate_email rejette un email invalide."""
    with pytest.raises(ValidationError):
        validate_email("invalid-email")
```

## Async/Await

- Utiliser `async`/`await` pour les opérations I/O
- Préférer `asyncio.gather()` pour les appels parallèles
- Toujours await les coroutines

```python
async def fetch_user(user_id: str) -> User:
    """Récupère un utilisateur de façon asynchrone."""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"/users/{user_id}")
        return User(**response.json())
```

## Sécurité

- Ne jamais exposer de secrets dans le code
- Utiliser des variables d'environnement pour la configuration
- Valider et assainir toutes les entrées utilisateur
- Utiliser des paramètres bindés pour les requêtes SQL

## Outils Recommandés

- **Black** : Formatage automatique
- **Ruff** : Linting ultra-rapide
- **mypy** : Vérification de types statique
- **pytest** : Framework de tests
