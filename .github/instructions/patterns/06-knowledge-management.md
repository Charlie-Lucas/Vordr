# Pattern 6: Knowledge Management

**Documentation détaillée pour gestion de la connaissance et apprentissage continu.**

---

## Vue d'Ensemble

Ce pattern définit comment capturer, organiser, et réutiliser la connaissance générée pendant l'exécution des tâches.

## Types de Connaissance

### 1. Design Decisions

**Quand** : Chaque fois qu'un choix technique est fait.

```typescript
// Pattern de documentation de décision
function document_decision(decision_data) {
  manage_document("create", {
    project_id: current_project_id,
    title: `[Decision] ${decision_data.topic}`,
    document_type: "design",
    content: {
      context: decision_data.context,
      decision: decision_data.decision,
      rationale: decision_data.rationale,
      alternatives_considered: decision_data.alternatives,
      trade_offs: decision_data.trade_offs,
      timestamp: new Date().toISOString(),
      decided_by: "mon-chatmode",
      impact: decision_data.impact,
      reversibility: decision_data.reversible ? "reversible" : "irreversible"
    },
    tags: [decision_data.domain, "decision"],
    author: "mon-chatmode"
  })
}

// Exemple d'utilisation
document_decision({
  topic: "Authentication Token Storage",
  context: "Need to store JWT tokens on client side",
  decision: "Use httpOnly cookies",
  rationale: "Best security vs convenience trade-off",
  alternatives: [
    {
      name: "localStorage",
      rejected_because: "Vulnerable to XSS attacks"
    },
    {
      name: "sessionStorage",
      rejected_because: "Lost on tab close, poor UX"
    }
  ],
  trade_offs: "Slightly more complex to implement, requires CORS config",
  impact: "high",
  reversible: false,
  domain: "security"
})
```

### 2. Implementation Patterns

**Quand** : Pattern réutilisable découvert.

```typescript
// Documenter pattern réutilisable
function document_pattern(pattern_data) {
  manage_document("create", {
    project_id: current_project_id,
    title: `[Pattern] ${pattern_data.name}`,
    document_type: "guide",
    content: {
      name: pattern_data.name,
      problem: pattern_data.problem,
      solution: pattern_data.solution,
      when_to_use: pattern_data.when_to_use,
      when_not_to_use: pattern_data.when_not_to_use,
      implementation: pattern_data.code_example,
      related_patterns: pattern_data.related,
      examples_in_codebase: pattern_data.examples
    },
    tags: ["pattern", pattern_data.category],
    author: "mon-chatmode"
  })
}

// Exemple
document_pattern({
  name: "Repository Pattern for Database Access",
  problem: "Direct database calls scattered throughout codebase",
  solution: "Centralize data access in repository classes",
  when_to_use: "When you have multiple data sources or complex queries",
  when_not_to_use: "Simple CRUD with single data source",
  code_example: `
class UserRepository:
    def __init__(self, db):
        self.db = db
    
    async def get_by_email(self, email):
        return await self.db.users.find_one({"email": email})
  `,
  category: "architecture",
  related: ["Service Pattern", "Unit of Work"],
  examples: ["src/repositories/user_repository.py"]
})
```

### 3. Lessons Learned

**Quand** : Fin de tâche ou découverte importante.

```typescript
// Capturer lessons learned
function capture_lessons(task_id, lessons) {
  manage_task("update", {
    task_id: task_id,
    metadata: {
      ...existing_metadata,
      lessons_learned: lessons.map(lesson => ({
        lesson: lesson.what,
        context: lesson.where,
        impact: lesson.how_much,
        applies_to: lesson.related_areas,
        timestamp: new Date().toISOString()
      }))
    }
  })
  
  // Si lesson importante, créer document
  const important_lessons = lessons.filter(l => l.impact === "high")
  
  if (important_lessons.length > 0) {
    manage_document("create", {
      project_id: current_project_id,
      title: `[Lessons] From ${task.title}`,
      document_type: "note",
      content: {
        task: task.title,
        lessons: important_lessons,
        recommendations: "How to avoid/leverage in future"
      },
      tags: ["lessons-learned", task.feature],
      author: "mon-chatmode"
    })
  }
}

// Exemple
capture_lessons("task-123", [
  {
    what: "Library X has memory leak with large datasets",
    where: "Data processing pipeline",
    how_much: "high",
    related_areas: ["backend", "performance"]
  },
  {
    what: "Approach Y much faster than Z for this use case",
    where: "Authentication flow",
    how_much: "medium",
    related_areas: ["backend", "optimization"]
  }
])
```

### 4. Gotchas & Pitfalls

**Quand** : Problème non-obvious rencontré.

```typescript
// Documenter gotchas pour éviter répétition
function document_gotcha(gotcha_data) {
  manage_document("create", {
    project_id: current_project_id,
    title: `[Gotcha] ${gotcha_data.title}`,
    document_type: "note",
    content: {
      problem: gotcha_data.problem,
      symptoms: gotcha_data.symptoms,
      root_cause: gotcha_data.root_cause,
      solution: gotcha_data.solution,
      prevention: gotcha_data.how_to_prevent,
      affected_areas: gotcha_data.where_else,
      discovered_by: "mon-chatmode",
      discovered_during: gotcha_data.task_id
    },
    tags: ["gotcha", gotcha_data.domain],
    author: "mon-chatmode"
  })
}

// Exemple
document_gotcha({
  title: "PyBullet coordinate system mismatch",
  problem: "Robot movement incorrect in simulation",
  symptoms: "Robot moves opposite direction",
  root_cause: "PyBullet uses Y-up, our models use Z-up",
  solution: "Apply coordinate transformation: swap Y and Z",
  how_to_prevent: "Always check coordinate system when importing models",
  where_else: ["All 3D model imports", "URDF files"],
  task_id: "task-456",
  domain: "robotics"
})
```

### 5. Version History

**Quand** : Changements significatifs à documents ou code.

```typescript
// Créer snapshot avant changement majeur
function create_version_snapshot(field, content, reason) {
  manage_version("create", {
    project_id: current_project_id,
    field_name: field,
    content: content,
    change_summary: reason,
    created_by: "mon-chatmode"
  })
}

// Avant refactoring majeur
create_version_snapshot(
  "docs",
  current_documents,
  "Snapshot before API redesign"
)

// Après, si besoin rollback
manage_version("restore", {
  project_id: current_project_id,
  field_name: "docs",
  version_number: 3  // Version avant changement
})
```

## RAG Knowledge Base

### Best Practices Recherche

```typescript
// ✅ BON: Query courte et ciblée
rag_search_knowledge_base({
  query: "JWT authentication FastAPI",  // 2-4 keywords
  source_id: "fastapi-docs",
  match_count: 5
})

// ❌ MAUVAIS: Query trop longue
rag_search_knowledge_base({
  query: "how to implement JWT token based authentication in FastAPI with secure password hashing and token refresh",  // Trop long!
  match_count: 5
})
```

### Workflow RAG Complet

```typescript
async function research_topic(topic) {
  console.log(`📚 Researching: ${topic}`)
  
  // 1. Lister sources disponibles
  const sources = rag_get_available_sources()
  console.log(`Found ${sources.length} knowledge sources`)
  
  // 2. Identifier sources pertinentes
  const relevant_sources = sources.filter(s => 
    s.title.toLowerCase().includes(topic.toLowerCase()) ||
    s.description?.includes(topic)
  )
  
  // 3. Rechercher dans chaque source pertinente
  const all_results = []
  
  for (const source of relevant_sources) {
    const results = rag_search_knowledge_base({
      query: topic,
      source_id: source.id,
      match_count: 3
    })
    
    all_results.push(...results.results)
  }
  
  // 4. Lire pages complètes les plus pertinentes
  const top_pages = all_results.slice(0, 3)
  
  for (const page of top_pages) {
    const full_content = rag_read_full_page({
      page_id: page.page_id
    })
    
    console.log(`📄 ${page.title}: ${full_content.page.preview}`)
  }
  
  // 5. Rechercher exemples de code
  const code_examples = rag_search_code_examples({
    query: topic,
    match_count: 3
  })
  
  console.log(`💻 Found ${code_examples.results.length} code examples`)
  
  // 6. Documenter sources consultées
  return {
    sources_consulted: relevant_sources.map(s => s.id),
    pages_read: top_pages.map(p => p.url),
    code_examples: code_examples.results.map(e => e.id),
    summary: "Research summary..."
  }
}
```

## Knowledge Retrieval Patterns

### Pattern 1: Just-in-Time Learning

```typescript
// Avant d'implémenter quelque chose de nouveau
async function learn_before_implement(feature) {
  // Rechercher best practices
  const best_practices = rag_search_knowledge_base({
    query: `${feature} best practices`,
    match_count: 3
  })
  
  // Rechercher exemples
  const examples = rag_search_code_examples({
    query: feature,
    match_count: 3
  })
  
  // Rechercher pitfalls connus
  const gotchas = find_documents(
    project_id: current_project_id,
    query: `gotcha ${feature}`
  )
  
  return {
    best_practices: best_practices.results,
    examples: examples.results,
    known_issues: gotchas
  }
}
```

### Pattern 2: Learning from Past Tasks

```typescript
// Avant tâche similaire, consulter tâches passées
async function learn_from_similar_tasks(current_task) {
  // Trouver tâches similaires complétées
  const similar_tasks = find_tasks({
    query: current_task.title,
    filter_by: "status",
    filter_value: "done"
  })
  
  // Extraire lessons learned
  const lessons = similar_tasks
    .filter(t => t.metadata.lessons_learned)
    .flatMap(t => t.metadata.lessons_learned)
  
  // Trouver documents associés
  const related_docs = []
  for (const task of similar_tasks) {
    if (task.metadata.design_document) {
      const doc = find_documents({
        project_id: current_project_id,
        document_id: task.metadata.design_document
      })
      related_docs.push(doc)
    }
  }
  
  console.log(`
📖 Learning from ${similar_tasks.length} similar tasks
💡 ${lessons.length} lessons found
📄 ${related_docs.length} related documents
  `)
  
  return { lessons, related_docs }
}
```

### Pattern 3: Cross-Project Learning

```typescript
// Rechercher patterns à travers tous les projets
async function search_across_projects(topic) {
  // Tous les projets
  const all_projects = find_projects()
  
  // Rechercher documents dans chaque projet
  const cross_project_knowledge = []
  
  for (const project of all_projects) {
    const docs = find_documents({
      project_id: project.id,
      query: topic
    })
    
    cross_project_knowledge.push({
      project: project.title,
      documents: docs
    })
  }
  
  return cross_project_knowledge
}
```

## Knowledge Sharing

### Pattern: Export Knowledge

```typescript
// Exporter connaissance pour réutilisation
function export_project_knowledge(project_id) {
  // Récupérer tous les documents
  const docs = find_documents({ project_id })
  
  // Récupérer toutes les tâches complétées avec lessons
  const tasks = find_tasks({
    filter_by: "project",
    filter_value: project_id
  })
  
  const tasks_with_lessons = tasks.filter(t => 
    t.status === "done" && 
    t.metadata.lessons_learned
  )
  
  // Compiler knowledge pack
  const knowledge_pack = {
    project_id: project_id,
    exported_at: new Date().toISOString(),
    documents: docs,
    lessons: tasks_with_lessons.flatMap(t => t.metadata.lessons_learned),
    patterns: docs.filter(d => d.document_type === "guide"),
    decisions: docs.filter(d => d.title.startsWith("[Decision]")),
    gotchas: docs.filter(d => d.title.startsWith("[Gotcha]"))
  }
  
  return knowledge_pack
}
```

## Best Practices

### ✅ À FAIRE

- Documenter décisions AU MOMENT où elles sont prises
- Capturer lessons learned à la fin de chaque tâche
- Rechercher knowledge base AVANT d'implémenter
- Partager gotchas découverts
- Créer versions avant changements majeurs
- Utiliser queries RAG courtes et ciblées

### ❌ À ÉVITER

- Attendre la fin pour documenter (vous oublierez!)
- Ignorer lessons des tâches passées
- Réinventer la roue sans rechercher
- Garder les gotchas pour soi
- Ne pas versionner les documents
- Queries RAG trop longues ou vagues

---

**Ce pattern transforme l'expérience de chaque tâche en connaissance réutilisable pour tout le système.**
