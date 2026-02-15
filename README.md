# Todo Phase I - In-Memory Console Application

A command-line todo application built with clean architecture principles using STRICT Spec-Driven Development.

## Project Overview

This is Phase I of the "Evolution of Todo" Hackathon project. It implements a basic, in-memory todo application with full CRUD operations, persistent ID sequencing, and clean separation of concerns.

### Key Features

- ✅ **Add Tasks** - Create tasks with title and optional description
- ✅ **View Tasks** - Display all tasks with their status (Pending/Completed)
- ✅ **Update Tasks** - Modify title and description of existing tasks
- ✅ **Delete Tasks** - Remove tasks from the list
- ✅ **Mark Complete/Incomplete** - Toggle task completion status
- ✅ **In-Memory Storage** - All data stored in-memory (no database)
- ✅ **Auto-Incrementing IDs** - Never-reused task identifiers
- ✅ **Input Validation** - Comprehensive validation per specification
- ✅ **Clean Architecture** - Model, Service, and CLI layers

## Project Structure

```
.
├── constitution.md          # Core principles and rules
├── CLAUDE.md               # Implementation plan and workflow
├── README.md               # This file
├── pyproject.toml          # Python project configuration
├── specs/
│   ├── overview.md         # Project overview and goals
│   ├── architecture.md     # Clean architecture design
│   ├── features/
│   │   └── task-crud.md   # Detailed feature specs with AC
│   └── cli/
│       └── commands.md     # CLI command specifications
├── specs-history/          # Archive of spec versions
└── src/
    ├── main.py             # Application entry point
    ├── models.py           # Task dataclass (immutable)
    ├── services.py         # Business logic and data store
    └── cli.py              # Command-line interface
```

## Setup Instructions

### Prerequisites

- **Python 3.13+** (or 3.10+)
- **UV** - Package manager (install via `pip install uv`)

### Installation

1. **Clone/navigate to project directory**:
   ```bash
   cd hackathon-phase1-todo
   ```

2. **Install dependencies with UV**:
   ```bash
   uv sync
   ```

3. **OR use Python directly** (UV optional):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt  # If you have one
   ```

### Running the Application

```bash
python3 -m src.main
```

Or if using UV:
```bash
uv run src/main.py
```

## Usage Guide

### Interactive Commands

When the application starts, you'll see the command prompt:

```
>>> Enter command (add/list/update/delete/complete/incomplete/exit):
```

#### 1. Add Task

```
>>> add
Enter title: Buy groceries
Enter description (optional): Milk, eggs, bread
✓ Task created with ID 1
```

#### 2. View All Tasks

```
>>> list

=== Your Tasks ===
[1] Buy groceries (Pending)
[2] Read book (Completed)
[3] Fix website (Pending)
```

#### 3. Update Task

```
>>> update
Enter task ID: 1
Enter new title (or press Enter to keep): Buy organic groceries
Enter new description (or press Enter to keep): Farmers market only
✓ Task updated
```

#### 4. Mark Task Complete

```
>>> complete
Enter task ID to mark as complete: 1
✓ Task marked as complete
```

#### 5. Mark Task Incomplete

```
>>> incomplete
Enter task ID to mark as incomplete: 2
✓ Task marked as incomplete
```

#### 6. Delete Task

```
>>> delete
Enter task ID to delete: 3
✓ Task deleted
```

#### 7. Exit Application

```
>>> exit
```

## Architecture

The application follows **Clean Architecture** principles with three main layers:

### 1. Model Layer (`models.py`)

- **Task**: Immutable dataclass representing a task
- Fields: `id`, `title`, `description`, `completed`, `created_at`, `updated_at`
- Frozen to prevent accidental modifications

### 2. Service Layer (`services.py`)

- **Store**: In-memory data container
  - Manages task dictionary
  - Handles auto-incrementing IDs
  - Provides CRUD methods

- **TodoService**: Business logic orchestrator
  - Validates all inputs
  - Enforces business rules
  - No knowledge of CLI

- **Exceptions**: Custom error types
  - `NoTaskFound`: Task doesn't exist
  - `InvalidOperation`: Business logic violation

### 3. CLI Layer (`cli.py`)

- **TodoCLI**: User interaction handler
  - Prompts and input parsing
  - Command dispatch
  - Result presentation
  - Error display

### Dependency Flow

```
main.py
  ├─ creates Store
  ├─ creates TodoService(store)
  ├─ creates TodoCLI(service)
  └─ calls cli.run()

TodoCLI → TodoService → Store
                    ↓
               Task (immutable)
```

## Validation Rules

### Task Title
- **Required**: Must be provided
- **Length**: 1–200 characters
- **Format**: Any text allowed (trimmed)

### Task Description
- **Optional**: Can be empty
- **Length**: 0–1000 characters
- **Format**: Any text allowed (trimmed)

### Task ID
- **Format**: Positive integer
- **Source**: Auto-generated
- **Reuse**: Never (even after deletion)

## Data Model

### Task Example

```python
Task(
    id=1,
    title="Buy groceries",
    description="Milk, eggs, bread",
    completed=False,
    created_at=datetime(2026, 2, 15, 10, 0, 0),
    updated_at=datetime(2026, 2, 15, 10, 0, 0)
)
```

### Task Lifecycle

1. **Created**: `completed=False`, both timestamps set to NOW
2. **Updated**: title/description changed, `updated_at` changes to NOW, `created_at` unchanged
3. **Completed**: `completed=True`, `updated_at` changes to NOW
4. **Incomplete**: `completed=False`, `updated_at` changes to NOW
5. **Deleted**: Removed from store, ID never reused

## Error Handling

All errors are caught at the CLI layer and displayed user-friendly:

```
Error: Title must be 1-200 characters
Error: Task not found with ID 5
Error: Please enter a valid task ID
```

No stack traces shown to users. Invalid commands simply show:

```
Unknown command. Try again.
```

## Spec Compliance

This implementation follows **strict Spec-Driven Development**:

1. ✅ [constitution.md](constitution.md) - Core principles
2. ✅ [specs/overview.md](specs/overview.md) - Project goals
3. ✅ [specs/architecture.md](specs/architecture.md) - System design
4. ✅ [specs/features/task-crud.md](specs/features/task-crud.md) - Feature specifications
5. ✅ [specs/cli/commands.md](specs/cli/commands.md) - CLI behavior
6. ✅ [CLAUDE.md](CLAUDE.md) - Implementation plan

All acceptance criteria are met. To verify:
- Run the application
- Execute each command
- Observe behavior matches specifications in `specs/`

## Code Quality

- ✅ All functions have type hints
- ✅ All functions have docstrings
- ✅ No global state (except bootstrap)
- ✅ Clean separation of concerns
- ✅ Proper error handling
- ✅ Input validation at service layer
- ✅ Python 3.13+ compatible

## Future Phases

Phase II and beyond could add:

- **Persistence**: Replace in-memory Store with database
- **API**: Add REST API layer on top of Service
- **Web UI**: Replace CLI with web interface
- **User Auth**: Add multi-user support
- **Advanced Features**: Tags, priorities, due dates, search

The architecture supports all of these without breaking the current Service layer.

## Example Session

```bash
$ python3 -m src.main
>>> Enter command (add/list/update/delete/complete/incomplete/exit): add
Enter title: Learn Python
Enter description (optional): Complete the tutorial
✓ Task created with ID 1

>>> Enter command: add
Enter title: Go to gym
Enter description (optional): 
✓ Task created with ID 2

>>> Enter command: list

=== Your Tasks ===
[1] Learn Python (Pending)
[2] Go to gym (Pending)

>>> Enter command: complete
Enter task ID to mark as complete: 1
✓ Task marked as complete

>>> Enter command: list

=== Your Tasks ===
[1] Learn Python (Completed)
[2] Go to gym (Pending)

>>> Enter command: exit
```

## Contributing

This project follows strict Spec-Driven Development:

1. **Before coding**: Update specs in `specs/` folder
2. **Document changes**: Update [CLAUDE.md](CLAUDE.md)
3. **Verify compliance**: Test against acceptance criteria
4. **Refine if needed**: Update spec, then re-implement

See [CLAUDE.md](CLAUDE.md) for the complete workflow.

## License

Phase I - Evolution of Todo Hackathon Project

---

**Built with**: Python 3.13, Clean Architecture, Spec-Driven Development

**Last Updated**: February 15, 2026
