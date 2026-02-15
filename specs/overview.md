# Specification Overview: Phase I - In-Memory Todo Console App

## Project Summary

A command-line todo application that allows users to manage tasks stored entirely in memory. This is the foundational phase with core CRUD operations and task status management.

### Goals
1. Create a working console interface for task management
2. Demonstrate clean architecture with separation of concerns
3. Establish spec-driven development workflow
4. Provide foundation for future phases (persistence, API, UI)

## Core Features (MVP)

### Feature 1: Add Task (Create)
- User enters title and description
- System generates unique ID
- Task saved to in-memory store
- Confirmation shown with ID

### Feature 2: View Task List
- Display all tasks (or "No tasks" if empty)
- Show ID, title, and status (Pending/Completed)
- Pagination not required for Phase 1

### Feature 3: Update Task
- Modify title and/or description
- Updated_at timestamp changes
- ID and completed status unchanged

### Feature 4: Mark Task Complete/Incomplete
- Toggle completed status
- Updated_at timestamp changes
- Title and description unchanged

### Feature 5: Delete Task
- Remove task by ID
- Confirmation message shown
- ID never reused

## Non-Features (Out of Scope)

- ❌ Database persistence
- ❌ User authentication
- ❌ Multiple user accounts
- ❌ Due dates or priorities
- ❌ Task categories/tags
- ❌ Search or filtering
- ❌ Export/import
- ❌ Undo/redo
- ❌ Task descriptions in list view (show only in detail)

## Tech Stack

| Component | Requirement |
|-----------|-------------|
| Language | Python 3.13+ |
| Package Manager | UV |
| Architecture | Clean (Model/Service/CLI layers) |
| Storage | In-memory (no persistence) |
| UI | Command-line interface |

## Constraints

1. **In-Memory Only**: All data lost on exit
2. **Single Session**: No multi-user or concurrent access
3. **Console Only**: No GUI or web interface
4. **Basic Operations**: CRUD + status toggle only
5. **No External Dependencies**: Use only Python stdlib + UV

## Data Model

### Task Object

```
Task:
  - id: int (auto-generated, immutable)
  - title: str (1-200 characters)
  - description: str (0-1000 characters, optional)
  - completed: bool (default: False)
  - created_at: datetime
  - updated_at: datetime
```

### Task Lifecycle

```
Created (completed=False)
  ↓
User marks complete → completed=True, updated_at changes
  ↓
User marks incomplete → completed=False, updated_at changes
  ↓
User updates → title/description change, updated_at changes
  ↓
User deletes → removed from store
```

## Success Criteria

- [x] Constitution written and approved
- [ ] User can add tasks via CLI
- [ ] User can view all tasks with status
- [ ] User can update task title/description
- [ ] User can mark task complete/incomplete
- [ ] User can delete task
- [ ] All input validated per specification
- [ ] Errors handled gracefully (no crashes)
- [ ] Code follows clean architecture
- [ ] Code fully typed with type hints
- [ ] No external dependencies (except UV)

## Acceptance Criteria

See [task-crud.md](features/task-crud.md) and [commands.md](cli/commands.md) for detailed acceptance criteria per feature.
