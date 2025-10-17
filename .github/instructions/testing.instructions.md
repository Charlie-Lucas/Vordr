---
applyTo: "**/*.test.*,**/*.spec.*,**/tests/**/*"
description: "Standards de tests pour ce projet"
---

# Standards de Tests

## Principes Généraux

- **Tests automatisés obligatoires** pour toute nouvelle fonctionnalité
- **Couverture de code** minimum de 80% pour le code critique
- **Tests rapides** : privilégier les tests unitaires, limiter les tests d'intégration
- **Tests déterministes** : pas de dépendances à l'heure, pas de random sans seed

## Nomenclature

### Fichiers de Tests
- Fichiers : `*.test.ts`, `*.spec.py`, selon la convention du projet
- Dossier : `tests/` ou `__tests__/` selon la convention du langage
- Miroir de la structure du code source

### Nommage des Tests
```
test_<fonction>_<scénario>_<résultat_attendu>
```

Exemples :
- `test_calculate_total_with_valid_items_returns_sum`
- `test_user_login_with_invalid_password_raises_error`
- `test_fetch_data_when_network_fails_returns_cached_data`

## Structure d'un Test

### Pattern AAA (Arrange-Act-Assert)

```typescript
describe('UserService', () => {
  it('should create a new user with valid data', async () => {
    // Arrange - Préparer les données et les mocks
    const userData = {
      name: 'John Doe',
      email: 'john@example.com'
    };
    const mockRepository = createMockRepository();

    // Act - Exécuter l'action
    const result = await userService.createUser(userData);

    // Assert - Vérifier le résultat
    expect(result).toBeDefined();
    expect(result.name).toBe(userData.name);
    expect(mockRepository.save).toHaveBeenCalledOnce();
  });
});
```

### Pattern Given-When-Then (BDD)

```python
def test_shopping_cart_total_calculation():
    """
    Given: Un panier avec 3 articles à des prix différents
    When: Je calcule le total
    Then: Le total doit être la somme correcte
    """
    # Given
    cart = ShoppingCart()
    cart.add_item(Item(name="Book", price=10.00))
    cart.add_item(Item(name="Pen", price=2.50))
    cart.add_item(Item(name="Notebook", price=5.00))

    # When
    total = cart.calculate_total()

    # Then
    assert total == 17.50
```

## Types de Tests

### Tests Unitaires
- Tester une fonction/méthode isolée
- Mocker toutes les dépendances externes
- Rapides à exécuter (< 100ms par test)
- Couvrir les cas normaux et les cas limites

```typescript
// Tests unitaires - fonction pure
describe('calculateDiscount', () => {
  it('should return 10% discount for amounts over 100', () => {
    expect(calculateDiscount(150)).toBe(15);
  });

  it('should return 0 for amounts under 100', () => {
    expect(calculateDiscount(50)).toBe(0);
  });

  it('should handle edge case of exactly 100', () => {
    expect(calculateDiscount(100)).toBe(0);
  });
});
```

### Tests d'Intégration
- Tester l'interaction entre plusieurs composants
- Utiliser des bases de données de test ou en mémoire
- Vérifier les contrats entre modules

```python
@pytest.mark.integration
async def test_user_registration_flow():
    """Test du flux complet d'inscription utilisateur."""
    # Utiliser une vraie DB de test
    async with test_database():
        # Créer un utilisateur
        user_data = {
            "email": "test@example.com",
            "password": "SecurePass123"
        }
        response = await client.post("/register", json=user_data)
        
        assert response.status_code == 201
        
        # Vérifier que l'utilisateur existe en DB
        user = await User.get(email=user_data["email"])
        assert user is not None
        assert user.email_verified is False
```

### Tests End-to-End
- Tester le système complet comme un utilisateur
- Limiter leur nombre (lents et fragiles)
- Automatiser les scénarios critiques uniquement

## Mocking et Stubbing

### Quand Mocker
- Appels API externes
- Bases de données
- Système de fichiers
- Horloge système
- Services tiers (email, paiement, etc.)

### Exemple de Mock

```typescript
// Mock avec Jest
jest.mock('./emailService', () => ({
  sendEmail: jest.fn().mockResolvedValue({ success: true })
}));

describe('UserRegistration', () => {
  it('should send welcome email on successful registration', async () => {
    const emailService = require('./emailService');
    
    await registerUser({ email: 'user@example.com' });
    
    expect(emailService.sendEmail).toHaveBeenCalledWith(
      expect.objectContaining({
        to: 'user@example.com',
        template: 'welcome'
      })
    );
  });
});
```

## Cas à Tester

### Happy Path
- Le cas d'usage nominal avec des données valides

### Edge Cases
- Valeurs limites (0, -1, MAX_INT, chaîne vide)
- Collections vides ou avec un seul élément
- Valeurs nulles ou undefined

### Error Cases
- Données invalides
- Erreurs réseau
- Timeout
- Ressources non disponibles

## Assertions

### Bonnes Pratiques
- Une assertion principale par test (ou un groupe cohérent)
- Messages d'erreur explicites
- Utiliser les matchers appropriés

```typescript
// ❌ Mauvais
expect(result).toBe(true);

// ✅ Bon
expect(user.isActive).toBe(true);
expect(response.status).toBe(200);

// ✅ Encore mieux avec message
expect(order.status, 'Order should be pending after creation')
  .toBe('pending');
```

## Tests Asynchrones

```typescript
// Async/await
it('should fetch user data', async () => {
  const user = await fetchUser('123');
  expect(user.id).toBe('123');
});

// Promises
it('should reject with invalid ID', () => {
  return expect(fetchUser('invalid')).rejects.toThrow('Invalid ID');
});
```

## Fixtures et Setup

```python
import pytest

@pytest.fixture
def sample_user():
    """Fixture qui crée un utilisateur de test."""
    return User(
        id="123",
        name="Test User",
        email="test@example.com"
    )

@pytest.fixture(autouse=True)
def reset_database():
    """Fixture qui reset la DB avant chaque test."""
    database.clear()
    yield
    database.clear()

def test_user_creation(sample_user):
    """Test utilisant la fixture sample_user."""
    assert sample_user.name == "Test User"
```

## Performance des Tests

- Paralléliser les tests quand possible
- Utiliser des bases de données en mémoire pour les tests
- Éviter les `sleep()` - utiliser des attentes intelligentes
- Mettre en cache les fixtures coûteuses

## Anti-Patterns à Éviter

❌ **Tests fragiles** : dépendant de l'ordre d'exécution  
❌ **Tests flaky** : échouent aléatoirement  
❌ **Tests trop couplés** : testent l'implémentation au lieu du comportement  
❌ **Assertions multiples non liées** : tester plusieurs choses sans rapport  
❌ **Tests sans assertions** : tests qui ne vérifient rien  

## Commandes Utiles

```bash
# Exécuter tous les tests
npm test
pytest

# Exécuter avec couverture
npm test -- --coverage
pytest --cov

# Mode watch pour développement
npm test -- --watch
pytest --watch

# Tests d'un fichier spécifique
npm test user.test.ts
pytest tests/test_user.py

# Tests avec un pattern
npm test -- --testNamePattern="login"
pytest -k "login"
```

## Outils Recommandés

- **Jest** : Framework de test JavaScript/TypeScript
- **pytest** : Framework de test Python
- **Testing Library** : Tests React/Vue basés sur le comportement utilisateur
- **Cypress/Playwright** : Tests E2E
- **Coverage.py / Istanbul** : Couverture de code
