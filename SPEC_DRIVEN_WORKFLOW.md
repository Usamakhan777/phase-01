# Spec-Driven Development Workflow

This document explains how to make changes or add features to the Phase I Todo App using the established Spec-Driven Development workflow.

## Principles

All development follows this strict workflow:
1. **Specs First** - Update specifications BEFORE writing code
2. **Plan Second** - Document implementation plan
3. **Code Third** - Implement based on specs only
4. **Verify Fourth** - Test against acceptance criteria
5. **Refine Last** - Update specs if needed

**This order is sacred. Never skip steps.**

## For Adding Features (e.g., Phase II)

### Step 1: Update Specifications

**File**: `specs/overview.md` and/or `specs/features/task-features.md` (new file)

Add:
```
## Feature N: [Feature Name]

### User Story
As a [user], I want to [capability], so that [benefit].

### Acceptance Criteria
#### AC N.1: [Scenario]
- **Given**: [initial state]
- **When**: [action]
- **Then**: [expected result]
```

**Example for "Due Dates":**
```
## Feature 6: Due Dates

### User Story
As a user, I want to set due dates on tasks, so that I can prioritize by deadline.

### Acceptance Criteria
#### AC6.1: Add due date to task
- **Given**: User adding new task
- **When**: User enters optional due date
- **Then**: Task saved with due_at field
- **And**: Format: YYYY-MM-DD
```

### Step 2: Update Architecture (if needed)

**File**: `specs/architecture.md`

If feature requires architectural changes:
- Add new attributes to Task model
- Document new Service methods
- Describe CLI changes

**Example:**
```
### Task Model Enhancement
- Add `due_at: datetime | None` field (optional)
- Add `priority: str` field ("low", "medium", "high")
```

### Step 3: Update Commands Spec (if CLI changes)

**File**: `specs/cli/commands.md`

Add new command or modify existing:
```
## Command N: [COMMAND]

### Invocation
- User enters: `[command]`

### Flow
```
>>> [command]
[prompts]
✓ [success message]
```

### Prompts
1. [prompt text] (required/optional)
```

### Step 4: Update Implementation Plan

**File**: `CLAUDE.md`

Add new phase and tasks:
```
### Phase G: Feature Name

#### Task G.1: [Specific Task]
- **File**: `src/[filename].py`
- **Requirements**: [what to build]
- **Methods**: [what methods needed]
- **Output**: [deliverable]

#### Task G.2: [Next Task]
...
```

### Step 5: Implement Code

Follow the plan exactly. For each task:

1. Create or modify file as specified
2. Add all methods with signatures from plan
3. Add type hints and docstrings
4. No business logic outside Service layer
5. No print statements except in CLI layer

**Example:**
```python
# src/models.py - add to Task dataclass
due_at: datetime | None = None
priority: str = "medium"

# src/services.py - add to TodoService
def set_due_date(self, task_id: int, due_at: datetime) -> Task:
    """Set or update task due date.
    
    Args:
        task_id: Task ID
        due_at: Due date/time
    
    Returns:
        Updated Task with due_at set
    
    Raises:
        NoTaskFound: If task doesn't exist
    """
    original = self.get_task(task_id)
    # ... implementation
```

### Step 6: Verify Against Specs

For each acceptance criterion:

1. Run the application
2. Execute the scenario
3. Verify the result matches expectation
4. Document any issues

**Test Checklist:**
```
✓ AC6.1: Add due date works
✓ AC6.2: Due date required format
✓ AC6.3: Update due date works
✓ AC6.4: List shows due dates
✓ AC6.5: Sort by due date works
```

### Step 7: Refine (if needed)

If implementation doesn't match spec:
- Update spec to match reality (if intentional)
- OR fix code to match spec (recommended)

**Never** make code changes without updating specs.

## For Bug Fixes

### Process
1. Write acceptance criterion: "When [action], should [expected], not [actual]"
2. Add to appropriate spec file
3. Implement fix
4. Verify AC passes

**Example:**
```
## Bug Fix: Task list sorting

### Acceptance Criterion
- **Given**: Tasks with IDs 5, 2, 9, 1
- **When**: User enters "list"
- **Then**: Display order: [1], [2], [5], [9]
- **Not**: [5], [2], [9], [1]
```

## For Refactoring

### Process
1. All acceptance criteria must still pass
2. No behavior change allowed
3. Update code quality only
4. Document changes in specs-history

**Allowed refactors:**
- Rename variables (internal only)
- Add type hints (if missing)
- Split large functions
- Improve algorithm efficiency (same behavior)

**Not allowed:**
- Change Service API without updating CLI
- Change validation logic
- Alter data model (without spec update)

## File Organization

```
specs/                           # All specifications
├── overview.md                  # Project overview
├── architecture.md              # System design
├── features/                    # Feature specifications
│   ├── task-crud.md            # Phase I features
│   └── task-extensions.md       # Phase II+ features
├── cli/                         # CLI specifications
│   └── commands.md             # Command definitions
└── api/                         # (Future) API specs
    └── endpoints.md

specs-history/                  # Archive versions
├── 2026-02-15-phase1.md        # Snapshot of initial specs
└── ...

src/                            # Implementation
├── models.py                   # Data structures
├── services.py                 # Business logic
├── cli.py                      # User interface
├── api.py                      # (Future) REST API
└── main.py                     # Entry point
```

## Common Tasks

### Add a new command

1. **Spec**: Add entry to `specs/cli/commands.md`
2. **Architecture**: Describe in architecture.md
3. **Feature**: Add to task-crud.md (or new file)
4. **Plan**: Add method to TodoService in CLAUDE.md
5. **Code**: Add handler method to TodoCLI
6. **Service**: Add corresponding method to TodoService
7. **Verify**: Test all acceptance criteria

### Extend Task model

1. **Spec**: Add field to architecture.md
2. **Plan**: Add to CLAUDE.md (Phase A.1)
3. **Code**: Add field to Task dataclass
4. **Service**: Update Store and TodoService if needed
5. **CLI**: Update input/output as needed
6. **Verify**: Ensure all affected features still work

### Add validation rule

1. **Spec**: Define in AC criteria in task-crud.md
2. **Plan**: Document in CLAUDE.md where validation happens
3. **Code**: Add to TodoService validation section
4. **Error**: Define custom error if needed
5. **CLI**: Handle error display
6. **Verify**: Test edge cases

## Testing Strategy

### Manual Testing (Phase I level)

For each acceptance criterion:
```python
# Open terminal
$ python3 -m src.main

# Execute the scenario
>>> [command]
[inputs...]
[verify output]

# Test edge cases
>>> [command]
[invalid input]
[verify error handling]

>>> exit
```

### Automated Testing (Future phases)

```python
# tests/test_services.py
def test_feature_x():
    service = TodoService(Store())
    # Setup
    # Execute
    # Assert
```

## Releasing Changes

1. ✓ All specs updated
2. ✓ All code implemented
3. ✓ All AC tested and passing
4. ✓ No errors in console output
5. ✓ Code quality maintained
6. ✓ Documentation updated

Then:
- Commit to git with message referencing specs
- Tag version (e.g., `v1.1` for Phase I update)
- Update README if user-facing

## Spec Files Quick Reference

| File | Responsibility |
|------|-----------------|
| constitution.md | Core principles and constraints |
| CLAUDE.md | Implementation plan and task breakdown |
| specs/overview.md | Project goals and features |
| specs/architecture.md | System design and layer details |
| specs/features/* | Feature specifications with AC |
| specs/cli/commands.md | CLI command specifications |
| README.md | User-facing setup and usage |

## Golden Rules

1. **Specs are source of truth** - Code follows specs, not vice versa
2. **AC before code** - Write acceptance criteria before implementing
3. **No code without specs** - Never implement features not in specs
4. **Verify every AC** - Test every acceptance criterion after coding
5. **Update specs if needed** - If code is right and spec wrong, update spec
6. **Layer isolation** - Model independent, Service independent of CLI
7. **Type everything** - All functions must have type hints
8. **Document everything** - All functions need docstrings

## Example: Adding "Mark High Priority" Feature

### 1. Spec: Add to architecture.md

```
### New Field in Task Model
- `priority: str` - "low", "medium", "high" (default: "medium")

### New Method in TodoService
- `set_task_priority(task_id: int, priority: str) -> Task`
```

### 2. Spec: Add to task-crud.md

```
## Feature: Set Task Priority

### AC
- **Given**: User marks task as high priority
- **When**: User provides task ID and priority level
- **Then**: Task priority updated
- **And**: Only "low", "medium", "high" accepted
```

### 3. Spec: Add to commands.md

```
## Command: PRIORITY

>>> priority
Enter task ID: 1
Enter priority (low/medium/high): high
✓ Priority set to high
```

### 4. Plan: Update CLAUDE.md

```
#### Task C.2d: Add priority to update_task()
- **File**: `src/services.py`
- **Logic**: 
  - Add priority parameter to update_task()
  - Validate priority in ["low", "medium", "high"]
```

### 5. Code: Implement

```python
# models.py
priority: str = "medium"

# services.py
def set_task_priority(self, task_id: int, priority: str) -> Task:
    if priority not in ["low", "medium", "high"]:
        raise ValueError("Priority must be low/medium/high")
    original = self.get_task(task_id)
    updated = Task(
        id=original.id,
        title=original.title,
        description=original.description,
        completed=original.completed,
        priority=priority,  # NEW
        created_at=original.created_at,
        updated_at=datetime.now()
    )
    return self.store.update(updated)

# cli.py
def _set_priority(self) -> None:
    try:
        task_id = int(input("Enter task ID: ").strip())
        priority = input("Enter priority (low/medium/high): ").strip().lower()
        self.service.set_task_priority(task_id, priority)
        print("✓ Priority set")
    except (NoTaskFound, ValueError) as e:
        print(f"Error: {e}")
```

### 6. Verify

```
>>> priority
Enter task ID: 1
Enter priority (low/medium/high): invalid
Error: Priority must be low/medium/high

>>> priority
Enter task ID: 1
Enter priority (low/medium/high): high
✓ Priority set

>>> list
[1] Buy groceries (Completed)
...
```

### 7. Done!

Feature is complete, tested, and spec-compliant. 

---

**Remember: Specs Drive Development. Always.**
