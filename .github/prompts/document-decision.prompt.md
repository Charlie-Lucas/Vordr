# Document Decision

Document a technical decision or design in Archon Documents (not .md files).

## Purpose

This prompt helps you create structured documentation in Archon instead of scattered .md files.

Benefits:
- Centralized in Archon (searchable)
- Versioned automatically
- Linked to projects and tasks
- Structured JSON content
- Multi-agent collaboration

## Usage

```
Document [decision/design] for project [project-name]
```

## Workflow

### 1. Choose Document Type

Select appropriate type:

| Type | Use For |
|------|---------|
| `design` | Architecture decisions, technical designs |
| `spec` | Technical specifications, requirements |
| `prp` | Product Requirements |
| `api` | API documentation |
| `guide` | User guides, tutorials |
| `note` | Working notes, brainstorming |

### 2. Create Document

```typescript
manage_document("create", {
  project_id: "<project-id>",
  title: "[Clear, descriptive title]",
  document_type: "design|spec|guide|api|prp|note",
  content: {
    // Structured JSON content
    overview: "High-level summary",
    context: "Why this decision was made",
    decision: "What was decided",
    rationale: "Why this approach",
    alternatives_considered: ["Option A", "Option B"],
    consequences: {
      benefits: ["Benefit 1", "Benefit 2"],
      tradeoffs: ["Tradeoff 1"]
    },
    implementation_notes: "How to implement"
  },
  tags: ["relevant", "tags"],
  author: "<your-chatmode>"
})
```

### 3. Link to Task (if applicable)

```typescript
manage_task("update", {
  task_id: "<task-id>",
  metadata: {
    ...existing_metadata,
    related_document: "<doc-id>",
    document_section: "Specific section implemented"
  }
})
```

### 4. Create Version Snapshot (for major decisions)

```typescript
manage_version("create", {
  project_id: "<project-id>",
  field_name: "docs",
  content: [/* current documents state */],
  change_summary: "Added [decision] design document",
  created_by: "<your-chatmode>"
})
```

## Content Structure Examples

### Architecture Decision

```json
{
  "overview": "JWT-based authentication system",
  "context": "Need secure API authentication",
  "decision": "Use JWT with RS256 algorithm",
  "rationale": "Public key verification, better security",
  "alternatives_considered": [
    "Session-based auth (rejected: scalability)",
    "HS256 JWT (rejected: key distribution issues)"
  ],
  "architecture": {
    "components": ["AuthMiddleware", "TokenService"],
    "flow": "Login → Generate JWT → Validate → Refresh"
  },
  "implementation": {
    "libraries": ["pyjwt", "cryptography"],
    "configuration": "RS256 keys in env vars"
  }
}
```

### Technical Specification

```json
{
  "feature": "Servo Bracket Design",
  "version": "1.0",
  "requirements": {
    "functional": ["Fit SG90 servo", "M3 mounting holes"],
    "non_functional": ["3D printable", "PLA/ABS compatible"]
  },
  "specifications": {
    "dimensions": {"width": 20, "height": 30},
    "tolerances": "±0.2mm",
    "material": "PLA recommended"
  },
  "validation": {
    "test_method": "Physical fit test",
    "acceptance_criteria": "Servo fits snugly"
  }
}
```

### API Documentation

```json
{
  "endpoint": "/api/projects",
  "method": "POST",
  "description": "Create new project",
  "request": {
    "body": {
      "title": "string (required)",
      "description": "string (optional)"
    }
  },
  "response": {
    "200": {"project": "object", "project_id": "uuid"},
    "400": "Validation error"
  },
  "examples": [
    {
      "request": {"title": "My Project"},
      "response": {"success": true, "project_id": "abc-123"}
    }
  ]
}
```

## Finding Documents Later

```typescript
// Search documents
find_documents(project_id: "...", query: "authentication")

// Get specific document
find_documents(project_id: "...", document_id: "<doc-id>")

// Filter by type
find_documents(project_id: "...", document_type: "design")
```

## Version History

```typescript
// List versions
find_versions(project_id: "...", field_name: "docs")

// Get specific version
find_versions(
  project_id: "...",
  field_name: "docs",
  version_number: 3
)

// Rollback if needed
manage_version("restore", {
  project_id: "...",
  field_name: "docs",
  version_number: 2
})
```

## Example

```
Document the JWT authentication architecture for project auth-system
```

Will:
1. Create design document in Archon
2. Structure as JSON with decisions and rationale
3. Tag appropriately
4. Link to related task if exists
5. Create version snapshot
