# Vordr API Documentation

**Version** : 1.0 (à implémenter)  
**Base URL** : `http://localhost:8000/api`

---

## Authentication (à venir)

Les endpoints nécessiteront une authentification JWT.

```http
Authorization: Bearer <token>
```

## Endpoints

### Health Check

#### GET /health

Check si l'API est opérationnelle.

**Response** :
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2025-10-18T00:00:00Z"
}
```

---

### Models

#### POST /api/models/generate

Générer un nouveau modèle 3D paramétrique.

**Request Body** :
```json
{
  "type": "robot_wheel|motor_mount|servo_bracket|mount_bracket",
  "name": "custom_wheel_65mm",
  "parameters": {
    "diameter": 65,
    "width": 20,
    "spoke_count": 6
  }
}
```

**Response** :
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "custom_wheel_65mm",
  "type": "robot_wheel",
  "parameters": { ... },
  "physical_properties": {
    "mass_kg": 0.011,
    "volume_cm3": 10.47,
    "center_of_mass": [0, 0, 0],
    "inertia_tensor": [[...]]
  },
  "created_at": "2025-10-18T00:00:00Z"
}
```

**Status Codes** :
- `201` - Created
- `400` - Invalid parameters
- `500` - Generation failed

---

#### GET /api/models

Lister tous les modèles générés.

**Query Parameters** :
- `page` (int, default: 1) - Page number
- `per_page` (int, default: 20) - Items per page
- `type` (string, optional) - Filter by type
- `search` (string, optional) - Search in names

**Response** :
```json
{
  "items": [
    {
      "id": "uuid",
      "name": "...",
      "type": "...",
      "created_at": "..."
    }
  ],
  "total": 42,
  "page": 1,
  "per_page": 20,
  "pages": 3
}
```

---

#### GET /api/models/{id}

Obtenir détails d'un modèle spécifique.

**Response** :
```json
{
  "id": "uuid",
  "name": "...",
  "type": "...",
  "parameters": { ... },
  "physical_properties": { ... },
  "exports": [
    {
      "format": "STL",
      "file_path": "/artifacts/.../model.stl",
      "size_bytes": 12345,
      "created_at": "..."
    }
  ],
  "simulations": [
    {
      "id": "uuid",
      "stable": true,
      "created_at": "..."
    }
  ],
  "created_at": "...",
  "updated_at": "..."
}
```

**Status Codes** :
- `200` - OK
- `404` - Model not found

---

#### DELETE /api/models/{id}

Supprimer un modèle.

**Response** :
```json
{
  "message": "Model deleted successfully"
}
```

**Status Codes** :
- `204` - No Content
- `404` - Model not found

---

### Exports

#### POST /api/models/{id}/export

Exporter un modèle vers un format spécifique.

**Request Body** :
```json
{
  "format": "STL|STEP|URDF",
  "options": {
    "angular_tolerance": 0.1,
    "linear_deflection": 0.001
  }
}
```

**Response** :
```json
{
  "export_id": "uuid",
  "model_id": "uuid",
  "format": "STL",
  "file_path": "/artifacts/.../model.stl",
  "download_url": "/api/exports/uuid/download",
  "size_bytes": 12345,
  "created_at": "2025-10-18T00:00:00Z"
}
```

**Status Codes** :
- `201` - Export created
- `404` - Model not found
- `400` - Invalid format

---

#### GET /api/exports/{id}/download

Télécharger un fichier exporté.

**Response** :
Binary file with appropriate Content-Type

**Headers** :
- `Content-Type`: `application/octet-stream`
- `Content-Disposition`: `attachment; filename="model.stl"`

---

### Simulations

#### POST /api/models/{id}/simulate

Simuler le comportement physique d'un modèle.

**Request Body** :
```json
{
  "duration": 5.0,
  "gravity": [0, 0, -9.81],
  "initial_position": [0, 0, 0.1],
  "initial_orientation": [0, 0, 0, 1]
}
```

**Response** :
```json
{
  "simulation_id": "uuid",
  "model_id": "uuid",
  "results": {
    "stable": true,
    "final_position": [0, 0, 0.05],
    "final_orientation": [0, 0, 0, 1],
    "center_of_mass": [0, 0, 0.03],
    "collisions": 0,
    "duration": 5.0
  },
  "metrics": {
    "max_velocity": 0.1,
    "max_acceleration": 0.05
  },
  "created_at": "2025-10-18T00:00:00Z"
}
```

**Status Codes** :
- `201` - Simulation created
- `404` - Model not found
- `400` - Invalid parameters
- `500` - Simulation failed

---

## Error Responses

Tous les endpoints peuvent retourner des erreurs dans ce format :

```json
{
  "error": {
    "code": "INVALID_PARAMETERS",
    "message": "Diameter must be between 10 and 200mm",
    "details": {
      "field": "diameter",
      "value": 5,
      "constraint": "min: 10, max: 200"
    }
  }
}
```

### Error Codes

- `INVALID_PARAMETERS` - Paramètres invalides
- `MODEL_NOT_FOUND` - Modèle inexistant
- `GENERATION_FAILED` - Échec génération
- `EXPORT_FAILED` - Échec export
- `SIMULATION_FAILED` - Échec simulation
- `INTERNAL_ERROR` - Erreur serveur

---

## Rate Limiting (à implémenter)

- 100 requêtes / minute par IP
- 1000 requêtes / heure par utilisateur authentifié

Headers de réponse :
- `X-RateLimit-Limit`: Limite totale
- `X-RateLimit-Remaining`: Requêtes restantes
- `X-RateLimit-Reset`: Timestamp reset

---

## OpenAPI Documentation

Documentation interactive disponible à :
- Swagger UI : `http://localhost:8000/docs`
- ReDoc : `http://localhost:8000/redoc`
- OpenAPI JSON : `http://localhost:8000/openapi.json`

---

## Exemples d'Utilisation

### Python

```python
import requests

# Générer modèle
response = requests.post(
    "http://localhost:8000/api/models/generate",
    json={
        "type": "robot_wheel",
        "name": "my_wheel",
        "parameters": {
            "diameter": 65,
            "width": 20
        }
    }
)
model = response.json()

# Exporter en STL
response = requests.post(
    f"http://localhost:8000/api/models/{model['id']}/export",
    json={"format": "STL"}
)
export = response.json()

# Télécharger
response = requests.get(export['download_url'])
with open('model.stl', 'wb') as f:
    f.write(response.content)
```

### JavaScript

```javascript
// Générer modèle
const model = await fetch('http://localhost:8000/api/models/generate', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    type: 'robot_wheel',
    name: 'my_wheel',
    parameters: { diameter: 65, width: 20 }
  })
}).then(r => r.json());

// Exporter
const exportData = await fetch(
  `http://localhost:8000/api/models/${model.id}/export`,
  {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ format: 'STL' })
  }
).then(r => r.json());

// Télécharger
const blob = await fetch(exportData.download_url).then(r => r.blob());
```

---

## Références

- [Architecture](architecture.md)
- [Development Guide](development.md)
- Backend Code: [../backend-3d/src/api/](../backend-3d/src/api/)
