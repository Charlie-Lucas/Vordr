// MongoDB Initialization Script for Vordr
// This script runs automatically when MongoDB container starts for the first time

print('===========================================');
print('Starting Vordr Database Initialization');
print('===========================================');

// Switch to vordr database
db = db.getSiblingDB('vordr');

// Create application user
db.createUser({
  user: 'vordr_app',
  pwd: 'vordr_app_password_2024',  // Change in production!
  roles: [
    {
      role: 'readWrite',
      db: 'vordr'
    }
  ]
});

print('✅ Created application user: vordr_app');

// ============================================
// COLLECTION: models
// ============================================
db.createCollection('models', {
  validator: {
    $jsonSchema: {
      bsonType: 'object',
      required: ['name', 'type', 'parameters', 'created_at'],
      properties: {
        name: {
          bsonType: 'string',
          description: 'Model name - required'
        },
        type: {
          bsonType: 'string',
          enum: ['servo_bracket', 'motor_mount', 'wheel', 'spacer', 'mount_bracket', 'servo_horn', 'custom'],
          description: 'Model type - required'
        },
        parameters: {
          bsonType: 'object',
          description: 'Model parameters used for generation'
        },
        physical_properties: {
          bsonType: 'object',
          properties: {
            mass: { bsonType: 'double' },
            volume: { bsonType: 'double' },
            center_of_mass: { bsonType: 'array' },
            inertia_tensor: { bsonType: 'array' }
          }
        },
        file_paths: {
          bsonType: 'object',
          properties: {
            step: { bsonType: 'string' },
            stl: { bsonType: 'string' },
            urdf: { bsonType: 'string' }
          }
        },
        created_at: {
          bsonType: 'date',
          description: 'Creation timestamp - required'
        },
        updated_at: {
          bsonType: 'date'
        },
        tags: {
          bsonType: 'array',
          items: { bsonType: 'string' }
        }
      }
    }
  }
});

// Create indexes for models collection
db.models.createIndex({ name: 1 }, { unique: true });
db.models.createIndex({ type: 1 });
db.models.createIndex({ created_at: -1 });
db.models.createIndex({ tags: 1 });
db.models.createIndex({ 'physical_properties.mass': 1 });

print('✅ Created collection: models (with indexes)');

// ============================================
// COLLECTION: exports
// ============================================
db.createCollection('exports', {
  validator: {
    $jsonSchema: {
      bsonType: 'object',
      required: ['model_id', 'format', 'file_path', 'created_at'],
      properties: {
        model_id: {
          bsonType: 'objectId',
          description: 'Reference to models collection - required'
        },
        format: {
          bsonType: 'string',
          enum: ['step', 'stl', 'urdf', 'obj', 'dae'],
          description: 'Export format - required'
        },
        file_path: {
          bsonType: 'string',
          description: 'Path to exported file - required'
        },
        file_size: {
          bsonType: 'long',
          description: 'File size in bytes'
        },
        export_options: {
          bsonType: 'object',
          description: 'Options used during export'
        },
        success: {
          bsonType: 'bool',
          description: 'Export success status'
        },
        error_message: {
          bsonType: 'string'
        },
        created_at: {
          bsonType: 'date',
          description: 'Export timestamp - required'
        }
      }
    }
  }
});

// Create indexes for exports collection
db.exports.createIndex({ model_id: 1 });
db.exports.createIndex({ format: 1 });
db.exports.createIndex({ created_at: -1 });
db.exports.createIndex({ success: 1 });

print('✅ Created collection: exports (with indexes)');

// ============================================
// COLLECTION: simulations
// ============================================
db.createCollection('simulations', {
  validator: {
    $jsonSchema: {
      bsonType: 'object',
      required: ['model_id', 'duration', 'stable', 'created_at'],
      properties: {
        model_id: {
          bsonType: 'objectId',
          description: 'Reference to models collection - required'
        },
        duration: {
          bsonType: 'double',
          description: 'Simulation duration in seconds - required'
        },
        gravity: {
          bsonType: 'array',
          items: { bsonType: 'double' },
          description: 'Gravity vector [x, y, z]'
        },
        initial_position: {
          bsonType: 'array',
          items: { bsonType: 'double' }
        },
        final_position: {
          bsonType: 'array',
          items: { bsonType: 'double' }
        },
        stable: {
          bsonType: 'bool',
          description: 'Stability result - required'
        },
        center_of_mass: {
          bsonType: 'array',
          items: { bsonType: 'double' }
        },
        collisions: {
          bsonType: 'int',
          description: 'Number of collisions detected'
        },
        metrics: {
          bsonType: 'object',
          description: 'Additional simulation metrics'
        },
        created_at: {
          bsonType: 'date',
          description: 'Simulation timestamp - required'
        }
      }
    }
  }
});

// Create indexes for simulations collection
db.simulations.createIndex({ model_id: 1 });
db.simulations.createIndex({ stable: 1 });
db.simulations.createIndex({ created_at: -1 });

print('✅ Created collection: simulations (with indexes)');

// ============================================
// COLLECTION: users (future)
// ============================================
db.createCollection('users', {
  validator: {
    $jsonSchema: {
      bsonType: 'object',
      required: ['username', 'email', 'created_at'],
      properties: {
        username: {
          bsonType: 'string',
          description: 'Unique username - required'
        },
        email: {
          bsonType: 'string',
          pattern: '^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$',
          description: 'Valid email address - required'
        },
        password_hash: {
          bsonType: 'string',
          description: 'Hashed password (never plain text!)'
        },
        role: {
          bsonType: 'string',
          enum: ['admin', 'user', 'viewer'],
          description: 'User role'
        },
        created_at: {
          bsonType: 'date',
          description: 'User creation timestamp - required'
        },
        last_login: {
          bsonType: 'date'
        },
        active: {
          bsonType: 'bool',
          description: 'User account status'
        }
      }
    }
  }
});

// Create indexes for users collection
db.users.createIndex({ username: 1 }, { unique: true });
db.users.createIndex({ email: 1 }, { unique: true });
db.users.createIndex({ role: 1 });

print('✅ Created collection: users (with indexes)');

// ============================================
// Insert sample data (optional, for testing)
// ============================================
print('');
print('Inserting sample data for testing...');

// Sample model
const sampleModel = db.models.insertOne({
  name: 'sample_servo_bracket_sg90',
  type: 'servo_bracket',
  parameters: {
    servo_type: 'SG90',
    mount_hole_diameter: 3.0,
    wall_thickness: 2.0
  },
  physical_properties: {
    mass: 0.015,
    volume: 1234.56,
    center_of_mass: [0.0, 0.0, 12.5],
    inertia_tensor: [
      [1.0, 0.0, 0.0],
      [0.0, 1.0, 0.0],
      [0.0, 0.0, 1.0]
    ]
  },
  file_paths: {
    step: 'artifacts/servo_bracket_sg90.step',
    stl: 'artifacts/servo_bracket_sg90.stl',
    urdf: 'artifacts/servo_bracket_sg90/servo_bracket_sg90.urdf'
  },
  tags: ['servo', 'bracket', 'SG90', 'sample'],
  created_at: new Date(),
  updated_at: new Date()
});

print('✅ Inserted sample model');

// Sample export
db.exports.insertOne({
  model_id: sampleModel.insertedId,
  format: 'step',
  file_path: 'artifacts/servo_bracket_sg90.step',
  file_size: 45678,
  export_options: {
    precision: 0.001,
    include_metadata: true
  },
  success: true,
  created_at: new Date()
});

print('✅ Inserted sample export');

// Sample simulation
db.simulations.insertOne({
  model_id: sampleModel.insertedId,
  duration: 5.0,
  gravity: [0.0, 0.0, -9.81],
  initial_position: [0.0, 0.0, 0.1],
  final_position: [0.0, 0.0, 0.05],
  stable: true,
  center_of_mass: [0.0, 0.0, 0.03],
  collisions: 0,
  metrics: {
    max_velocity: 0.05,
    energy_dissipated: 0.001
  },
  created_at: new Date()
});

print('✅ Inserted sample simulation');

// ============================================
// Display collection stats
// ============================================
print('');
print('===========================================');
print('Database Statistics');
print('===========================================');

print('Collections created:');
db.getCollectionNames().forEach(function(col) {
  const count = db[col].countDocuments();
  const indexes = db[col].getIndexes().length;
  print(`  - ${col}: ${count} documents, ${indexes} indexes`);
});

print('');
print('✅ Vordr database initialization complete!');
print('===========================================');
