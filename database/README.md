# Database - MongoDB

Configuration et schémas MongoDB pour Vordr.

## Collections

### models
Métadonnées des modèles 3D générés.

```json
{
  "_id": "ObjectId",
  "name": "robot_wheel_65mm",
  "type": "robot_wheel",
  "parameters": {
    "diameter": 65,
    "width": 20,
    "spoke_count": 6
  },
  "physical_properties": {
    "mass_kg": 0.011,
    "volume_cm3": 10.47,
    "center_of_mass": [0, 0, 0],
    "inertia_tensor": [[...]]
  },
  "created_at": "ISODate",
  "updated_at": "ISODate"
}
```

### exports
Historique des exports de modèles.

```json
{
  "_id": "ObjectId",
  "model_id": "ObjectId",
  "format": "STL|STEP|URDF",
  "file_path": "/artifacts/...",
  "size_bytes": 12345,
  "exported_at": "ISODate"
}
```

### simulations
Résultats des simulations PyBullet.

```json
{
  "_id": "ObjectId",
  "model_id": "ObjectId",
  "parameters": {
    "duration": 5.0,
    "gravity": [0, 0, -9.81]
  },
  "results": {
    "stable": true,
    "final_position": [0, 0, 0.05],
    "collisions": 0
  },
  "simulated_at": "ISODate"
}
```

### users (futur)
Gestion des utilisateurs.

```json
{
  "_id": "ObjectId",
  "email": "user@example.com",
  "created_at": "ISODate"
}
```

## Setup

Configuration dans `../.infrastructure/docker-compose.yml`

```yaml
services:
  mongodb:
    image: mongo:7.0
    ports:
      - "27017:27017"
    volumes:
      - mongodb_data:/data/db
      - ./database/init:/docker-entrypoint-initdb.d
```

## Initialization Scripts

Scripts dans `init/` sont exécutés au premier démarrage de MongoDB.

Example `init/01-init.js`:
```javascript
db = db.getSiblingDB('vordr');

// Créer collections avec validation
db.createCollection('models', {
  validator: { ... }
});

// Créer indexes
db.models.createIndex({ "name": 1 });
db.models.createIndex({ "created_at": -1 });
```

## Connection String

```
mongodb://localhost:27017/vordr
```

En production, utiliser authentification :
```
mongodb://user:password@mongodb:27017/vordr
```
