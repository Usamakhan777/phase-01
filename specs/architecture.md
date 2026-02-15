# Architecture Specification

## System Architecture Overview

```
┌─────────────────────────────────────────────────────┐
│                   TodoCLI (cli.py)                  │
│           User Interface & Command Dispatch         │
└────────┬────────────────────────────────────────────┘
         │ Uses
         ▼
┌─────────────────────────────────────────────────────┐
│              TodoService (services.py)              │
│         Business Logic & Validation                 │
└────────┬────────────────────────────────────────────┘
         │ Uses
         ▼
┌─────────────────────────────────────────────────────┐
│   ┌──────────────┐         ┌────────────────┐      │
│   │ Task Model   │         │ Store (Class)  │      │
│   │ (models.py)  │         │ (services.py)  │      │
│   └──────────────┘         └────────────────┘      │
│                                                     │
│              Data Layer (models.py)                 │
└─────────────────────────────────────────────────────┘
```

## Layer Responsibilities

### 1. Model Layer (models.py)

**Responsibility**: Define data structures

**Components**:
- `Task` dataclass:
  - `id: int` – Unique identifier assigned by system
  - `title: str` – Task name (1-200 chars)
  - `description: str` – Task details (0-1000 chars)
  - `completed: bool` – Status flag
  - `created_at: datetime` – Immutable creation timestamp
  - `updated_at: datetime` – Last modification timestamp

**Rules**:
- Task is immutable (frozen dataclass)
- Cannot be instantiated directly by CLI/Service (factory pattern via Service)
- No methods; pure data
- Type-hinted

### 2. Service Layer (services.py)

**Responsibility**: Business logic, validation, data operations

**Components**:

#### Store Class
- Holds in-memory dictionary of tasks
- Manages ID counter
- Methods:
  - `add(task: Task) -> Task`
  - `get(task_id: int) -> Task`
  - `get_all() -> List[Task]`
  - `update(task: Task) -> Task`
  - `delete(task_id: int) -> None`
  - `exists(task_id: int) -> bool`
  - `get_next_id() -> int`

#### TodoService Class
- Orchestrates Store operations
- Validates inputs
- Creates/updates Task objects
- Methods:
  - `add_task(title: str, description: str) -> Task`
  - `get_task(task_id: int) -> Task`
  - `get_all_tasks() -> List[Task]`
  - `update_task(task_id: int, title: str, description: str) -> Task`
  - `delete_task(task_id: int) -> None`
  - `complete_task(task_id: int) -> Task`
  - `incomplete_task(task_id: int) -> Task`

#### Exception Classes
- `NoTaskFound(Exception)` – Raised when task ID doesn't exist
- `InvalidOperation(Exception)` – Raised for invalid state changes

**Validation Rules**:
- Title: strip, check length [1, 200]
- Description: strip, check length [0, 1000]
- Task ID: must be positive integer, must exist
- All validation occurs BEFORE store modification

### 3. CLI Layer (cli.py)

**Responsibility**: User interaction, command dispatch, presentation

**Components**:

#### TodoCLI Class
- Manages main command loop
- Prompt for user input
- Display results and error messages
- Methods:
  - `run() -> None` – Main loop
  - `_show_menu() -> None` – Display available commands
  - `_prompt_task_details() -> Tuple[str, str]` – Get title and description
  - `_add_task() -> None` – Handle add command
  - `_list_tasks() -> None` – Handle list command
  - `_update_task() -> None` – Handle update command
  - `_delete_task() -> None` – Handle delete command
  - `_complete_task() -> None` – Handle complete command
  - `_incomplete_task() -> None` – Handle incomplete command

**Command Map**:
| Command | Handler | Behavior |
|---------|---------|----------|
| add | `_add_task()` | Prompt for title/description, create task |
| list | `_list_tasks()` | Display all tasks or "No tasks" |
| update | `_update_task()` | Prompt for ID and new title/description |
| delete | `_delete_task()` | Prompt for ID, remove task |
| complete | `_complete_task()` | Prompt for ID, mark complete |
| incomplete | `_incomplete_task()` | Prompt for ID, mark incomplete |
| exit | `run()` exits | Terminate program |
| (invalid) | show menu | Display error, show menu again |

**Display Format**:
```
=== Todo List ===
[1] Buy groceries (Pending)
[2] Read book (Completed)

>>> Enter command (add/list/update/delete/complete/incomplete/exit):
```

### 4. Main Entry Point (main.py)

**Responsibility**: Initialize and bootstrap the application

**Process**:
1. Create `Store()` instance
2. Create `TodoService(store)` instance
3. Create `TodoCLI(service)` instance
4. Call `cli.run()`

## Data Flow Examples

### Adding a Task

```
User Input
    ↓
CLI: _add_task()
    ↓
CLI: _prompt_task_details() → returns ("Buy milk", "2% milk from store")
    ↓
Service: add_task("Buy milk", "2% milk from store")
    ├─ Validate inputs
    ├─ Get next ID from Store
    ├─ Create Task object with timestamps
    ├─ Add to Store
    └─ Return Task
    ↓
CLI: Display "✓ Task created with ID 1"
```

### Updating a Task

```
User Input
    ↓
CLI: _update_task()
    ↓
CLI: Prompt for ID, title, description
    ↓
Service: update_task(task_id=1, title="New Title", description="New Desc")
    ├─ Validate inputs
    ├─ Get Task from Store (validate exists)
    ├─ Create updated Task with same ID, new title/desc, current timestamp
    ├─ Replace in Store
    └─ Return updated Task
    ↓
CLI: Display "✓ Task updated"
```

### Deleting a Task

```
User Input → CLI: _delete_task() → CLI: Prompt for ID
    ↓
Service: delete_task(task_id=1)
    ├─ Check if exists (raise NoTaskFound if not)
    ├─ Remove from Store
    └─ Return None
    ↓
CLI: Display "✓ Task deleted"
```

## Error Handling Flow

```
CLI Layer
    ↓
Service Layer (ValueError, NoTaskFound, InvalidOperation raised)
    ↓
CLI Layer catches exception
    ├─ Print user-friendly error message
    └─ Show menu again (continue loop)
    
(No stacktraces shown to user)
```

## Class Dependencies

```
main.py
  ├─ creates Store (from services.py)
  ├─ creates TodoService(store) (from services.py)
  └─ creates TodoCLI(service) (from cli.py)
       └─ has TodoService reference
           ├─ has Store reference
           └─ creates/returns Task objects

CLI does NOT directly depend on Store or Task
Service does NOT know about CLI
Model does NOT know about Service or CLI
```

## State Management

- **Store**: Holds all state, single instance per session
- **Service**: Stateless (except for one Store reference)
- **CLI**: Stateless (except for one Service reference)
- **Main**: Creates single instances, passes them through constructor chain

## Immutability & Safety

- Task objects are immutable (frozen dataclass)
- Store returns copies where applicable (not raw references)
- No shared mutable state between layers
- Thread safety not required (single-threaded console app)

## Scalability Considerations (Future Phases)

This architecture supports:
- **Phase 2**: Swap Store with DatabaseStore implementation
- **Phase 3**: Add API layer on top of Service
- **Phase 4**: Swap CLI with Web UI, keep Service unchanged
- Caching layer could be added to Service
- Authentication could be added to Service layer

---

**Architecture Approved**: This structure enables clean separation of concerns and future extensibility.
