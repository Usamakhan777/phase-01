# Constitution: Phase I - In-Memory Todo Console App

## 1. Coding Principles

### Clean Code
- Functions must be small and focused (single responsibility)
- Names must be clear and descriptive (no abbreviations)
- Maximum function length: 40 lines (excluding docstrings)
- Each module has one reason to change

### SOLID Principles
- **Single Responsibility**: Each class has one job
  - `Task` model: represent task data
  - `TodoService`: manage task operations
  - `TodoCLI`: handle user interaction
  - `Store`: persist in-memory data
- **Open/Closed**: Open for extension, closed for modification
- **Liskov Substitution**: Not applicable for Phase 1 (no inheritance required)
- **Interface Segregation**: Minimal interfaces, clear contracts
- **Dependency Inversion**: Services don't depend on CLI; CLI depends on services

## 2. In-Memory Data Rules

### Store Implementation
- Single global `Store` instance holds all tasks
- `Store` is a simple dictionary-like object: `{task_id: Task}`
- Task IDs are auto-incrementing integers (1, 2, 3...)
- ID counter never resets during session
- No persistence between sessions
- All operations are synchronous

### Data Integrity
- Tasks immutable after retrieval (return copies, not references)
- No null/None tasks in store
- Timestamps set only once (cannot modify created_at)
- Completed status is the only field modified via update

## 3. Error Handling Standards

### Exception Types
- `ValueError`: Invalid input (wrong title length, invalid ID format)
- `NoTaskFound`: Task doesn't exist (custom exception)
- `InvalidOperation`: Invalid state change (e.g., deleting non-existent task)

### Error Messages
- Must be user-friendly ("Task not found with ID 5")
- Must not expose internal stack traces in CLI
- All errors caught at CLI layer and shown to user

### Validation Rules
- **Task Title**: 1–200 characters, non-empty, trimmed
- **Task Description**: 0–1000 characters, optional, trimmed
- **Task ID**: Positive integer, must exist in store
- **Input Parsing**: All CLI inputs stripped of whitespace

## 4. CLI UX Guidelines

### User Interaction
- Clear prompts: `Enter title: ` (with trailing space)
- Confirmation messages: `✓ Task created with ID 1`
- Command case-insensitive (accept "Add", "ADD", "add")
- Main menu loops until user exits

### Command Format
- Commands are single words: `add`, `list`, `delete`, `update`, `complete`, `exit`
- No arguments in command line (use prompts instead)
- Invalid command: show menu again with message "Unknown command. Try again."

### List Display Format
```
[ID] Title (Status)
Example: [1] Buy groceries (Pending)
```

## 5. Naming Conventions

### Variables
- Task-related: `task`, `tasks`, `task_list`, `task_id`
- Service methods: `add_task()`, `delete_task()`, `get_task()`
- Store: `store`, `Store`
- Status: `completed` (boolean), `status` (human-readable)

### Class Names
- PascalCase: `Task`, `TodoService`, `TodoCLI`, `Store`, `NoTaskFound`

### File Names
- Snake_case: `models.py`, `services.py`, `cli.py`, `main.py`

## 6. Task ID Rules

### ID Generation
- Start at 1, increment by 1 for each new task
- ID is immutable (cannot be changed after creation)
- IDs never reused (even after task deletion)
- ID counter stored in `Store`

### ID Assignment
- Assigned by `TodoService.add_task()`, not by user
- ID always included in response

## 7. Validation Rules

### Input Validation (at Service Layer)
- Title: strip whitespace, check length [1, 200]
- Description: strip whitespace, check length [0, 1000]
- Task ID: must be integer, must exist in store
- Commands: must be in allowed command set

### Execution Validation (at Service Layer)
- Cannot update non-existent task
- Cannot delete non-existent task
- Cannot complete non-existent task
- Cannot create duplicate descriptions (allowed, no uniqueness constraint)

## 8. In-Memory Store Contract

### Store Class Responsibilities
- Hold dictionary of tasks
- Manage ID counter
- Provide get_next_id() method
- Provide add(task), remove(task_id), get(task_id), get_all() methods
- No direct access to internal state

### No Global State Corruption
- Store is initialized once in main.py
- Passed to Service, then to CLI
- Never reset or recreated during execution
- Survives all error conditions

## 9. Architecture Layers (Separation of Concerns)

### Model Layer (models.py)
- `Task` dataclass: id, title, description, completed, created_at, updated_at
- Pure data, no business logic
- Immutable design (frozen dataclass recommended)

### Service Layer (services.py)
- `TodoService`: all business logic
- `Store`: in-memory data container
- No knowledge of CLI
- No print statements
- All validation happens here

### CLI Layer (cli.py)
- `TodoCLI`: user interaction loop
- Responsible for prompts, parsing, display
- Error handling and user feedback
- No business logic

### Main (main.py)
- Instantiate Store
- Instantiate TodoService
- Instantiate TodoCLI
- Start CLI loop

## 10. Documentation Standards

### Function Docstrings
- One-liner summary (imperative mood)
- Args section (if applicable)
- Returns section
- Raises section (if applicable)

Example:
```python
def add_task(self, title: str, description: str) -> Task:
    """Create a new task and add to store.
    
    Args:
        title: Task title (1-200 chars)
        description: Task description (0-1000 chars)
    
    Returns:
        Created Task object with assigned ID
    
    Raises:
        ValueError: If title/description invalid length
    """
```

## 11. Type Hints

- All functions must have type hints
- Use standard types: `str`, `int`, `bool`, `dict`, `list`
- Import `List`, `Dict` from `typing` if needed
- Return type always specified

## 12. Testing Mindset (Not Phase 1, but guide future)

- Code written with testability in mind
- No hardcoded values in service layer
- Dependency injection via constructors
- Mockable components

---

**Constitution Approved**: This constitution is the unchangeable law. All specs and code must comply.
