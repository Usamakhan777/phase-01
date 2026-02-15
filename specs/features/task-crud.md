# Feature Specification: Task CRUD Operations

## Feature 1: Add Task (Create)

### User Story
As a user, I want to add a new task to my todo list, so that I can track things I need to do.

### Acceptance Criteria

#### AC1.1: User provides task title
- **Given**: User selects "add" command
- **When**: System prompts "Enter title: "
- **Then**: User enters a non-empty string (1-200 chars)
- **And**: System accepts and moves to description prompt

#### AC1.2: User provides optional task description
- **Given**: User successfully entered title
- **When**: System prompts "Enter description (optional): "
- **Then**: User enters string (0-1000 chars) or presses Enter for empty
- **And**: System accepts input

#### AC1.3: Task created and saved
- **Given**: User provided valid title and description
- **When**: Service processes add_task(title, description)
- **Then**: Task object created with:
  - Unique auto-incrementing ID (starting from 1)
  - Created_at = current datetime
  - Updated_at = current datetime
  - Completed = False
- **And**: Task added to Store

#### AC1.4: Confirmation message shown
- **Given**: Task successfully created
- **When**: Service returns Task object
- **Then**: CLI displays "✓ Task created with ID {id}"
- **And**: User returns to main menu

#### AC1.5: Title validation
- **Given**: User enters title
- **When**: Service validates input
- **Then**: Title must be 1-200 characters
- **And**: Title must be non-empty after trimming whitespace
- **If invalid**: Raise ValueError with message "Title must be 1-200 characters"

#### AC1.6: Description validation
- **Given**: User enters description
- **When**: Service validates input
- **Then**: Description may be 0-1000 characters
- **And**: Description is optional (empty string allowed)
- **If invalid**: Raise ValueError with message "Description must be 0-1000 characters"

#### AC1.7: Duplicate titles allowed
- **Given**: Two tasks with identical titles
- **When**: User adds both tasks
- **Then**: Both tasks created with different IDs
- **And**: No uniqueness constraint enforced

---

## Feature 2: View Task List

### User Story
As a user, I want to see all my tasks, so that I can review what I need to do.

### Acceptance Criteria

#### AC2.1: Display all tasks
- **Given**: User selects "list" command
- **When**: Service retrieves all tasks from Store
- **Then**: CLI displays one task per line
- **Format**: `[{id}] {title} ({status})`
- **Example**: `[1] Buy groceries (Pending)`

#### AC2.2: Status display
- **Given**: Task has completed=False
- **When**: CLI displays task
- **Then**: Status shown as "Pending"
- ---
- **Given**: Task has completed=True
- **When**: CLI displays task
- **Then**: Status shown as "Completed"

#### AC2.3: Empty list handling
- **Given**: Store has no tasks
- **When**: User selects "list" command
- **Then**: CLI displays "No tasks yet."
- **And**: User returns to main menu

#### AC2.4: Display order
- **Given**: Multiple tasks in Store
- **When**: Service returns get_all_tasks()
- **Then**: Tasks displayed in ID order (ascending)
- **And**: Order is deterministic

#### AC2.5: Description not shown in list
- **Given**: Tasks displayed in list
- **When**: CLI renders output
- **Then**: Only title shown in list view
- **Note**: Description shown only on individual task detail (future phase)

#### AC2.6: Sorted by ID
- **Given**: Tasks with IDs 5, 2, 9, 1
- **When**: get_all_tasks() called
- **Then**: Displayed as [1], [2], [5], [9]

---

## Feature 3: Update Task

### User Story
As a user, I want to update a task's title and description, so that I can fix mistakes or add new information.

### Acceptance Criteria

#### AC3.1: User provides task ID
- **Given**: User selects "update" command
- **When**: System prompts "Enter task ID: "
- **Then**: User enters integer
- **And**: System validates ID exists

#### AC3.2: User provides new title
- **Given**: Task ID is valid
- **When**: System prompts "Enter new title (or press Enter to keep): "
- **Then**: User enters string or presses Enter
- **And**: If empty, title remains unchanged

#### AC3.3: User provides new description
- **Given**: Task ID valid, new title provided/skipped
- **When**: System prompts "Enter new description (or press Enter to keep): "
- **Then**: User enters string or presses Enter
- **And**: If empty, description remains unchanged

#### AC3.4: Updated task saved
- **Given**: User provided valid ID and new values
- **When**: Service processes update_task(task_id, title, description)
- **Then**: Task object retrieved from Store
- **And**: New values applied (or original kept if empty input)
- **And**: Updated_at = current datetime
- **And**: Created_at not changed
- **And**: ID not changed
- **And**: Completed status not changed
- **And**: Updated Task saved to Store

#### AC3.5: Confirmation message shown
- **Given**: Task successfully updated
- **When**: Service returns updated Task
- **Then**: CLI displays "✓ Task updated"
- **And**: User returns to main menu

#### AC3.6: Task ID validation
- **Given**: User enters task ID
- **When**: Service validates input
- **Then**: ID must be positive integer
- **If not exists**: Raise NoTaskFound with message "Task not found with ID {id}"
- **And**: CLI displays error, returns to menu

#### AC3.7: Title validation (if changed)
- **Given**: User enters new title
- **When**: Service validates input
- **Then**: If non-empty, title must be 1-200 characters
- **And**: Empty input means keep original title
- **If invalid**: Raise ValueError with message "Title must be 1-200 characters"

#### AC3.8: Description validation (if changed)
- **Given**: User enters new description
- **When**: Service validates input
- **Then**: If non-empty, description must be 0-1000 characters
- **And**: Empty input means keep original description
- **If invalid**: Raise ValueError with message "Description must be 0-1000 characters"

#### AC3.9: Update with same values allowed
- **Given**: User selects update, then enters same title/description
- **When**: Service processes update_task()
- **Then**: Update proceeds normally
- **And**: Updated_at changes to current time (even though values same)

---

## Feature 4: Mark Task Complete/Incomplete

### User Story
As a user, I want to mark tasks as complete or incomplete, so that I can track my progress.

### Acceptance Criteria

#### AC4.1: Complete task
- **Given**: User selects "complete" command
- **When**: User provides valid task ID
- **Then**: Service processes complete_task(task_id)
- **And**: Task.completed set to True
- **And**: Updated_at = current datetime
- **And**: All other fields unchanged

#### AC4.2: Incomplete task
- **Given**: User selects "incomplete" command
- **When**: User provides valid task ID
- **Then**: Service processes incomplete_task(task_id)
- **And**: Task.completed set to False
- **And**: Updated_at = current datetime
- **And**: All other fields unchanged

#### AC4.3: Task ID validation
- **Given**: User enters task ID
- **When**: Service validates input
- **Then**: ID must be positive integer
- **If not exists**: Raise NoTaskFound with message "Task not found with ID {id}"

#### AC4.4: Completion confirmation
- **Given**: Task successfully marked complete
- **When**: Service returns updated Task
- **Then**: CLI displays "✓ Task marked as complete" or "✓ Task marked as incomplete"
- **And**: User returns to main menu

#### AC4.5: Idempotent operations
- **Given**: Task already completed
- **When**: User marks complete again
- **Then**: Task remains completed (no error)
- **And**: Updated_at still updates to current time

#### AC4.6: Timestamps update
- **Given**: Task submitted for complete/incomplete
- **When**: Status changed
- **Then**: Updated_at always changes to NOW
- **And**: Will differ from previous updated_at

---

## Feature 5: Delete Task

### User Story
As a user, I want to delete tasks, so that I can remove completed or unwanted tasks.

### Acceptance Criteria

#### AC5.1: User provides task ID
- **Given**: User selects "delete" command
- **When**: System prompts "Enter task ID to delete: "
- **Then**: User enters positive integer
- **And**: System validates ID exists

#### AC5.2: Task ID validation
- **Given**: User enters task ID
- **When**: Service validates input
- **Then**: ID must be positive integer
- **If not exists**: Raise NoTaskFound with message "Task not found with ID {id}"
- **And**: CLI displays error, returns to menu

#### AC5.3: Task removed from store
- **Given**: Task ID is valid and exists
- **When**: Service processes delete_task(task_id)
- **Then**: Task removed from Store
- **And**: Store.exists(task_id) returns False

#### AC5.4: Confirmation message shown
- **Given**: Task successfully deleted
- **When**: Service returns
- **Then**: CLI displays "✓ Task deleted"
- **And**: User returns to main menu

#### AC5.5: ID not reused
- **Given**: Task with ID 5 deleted
- **When**: User adds new task
- **Then**: New task gets ID 6 (or next ID in sequence)
- **And**: ID 5 never assigned again in same session

#### AC5.6: Cannot delete already deleted task
- **Given**: User deletes task ID 5
- **When**: User tries to delete task ID 5 again
- **Then**: Service raises NoTaskFound
- **And**: CLI displays error message, returns to menu

#### AC5.7: References cleaned
- **Given**: Task deleted
- **When**: User lists tasks
- **Then**: Deleted task does not appear
- **And**: No orphaned references exist

---

## Input Validation Rules (All Features)

### Title Input
- Minimum: 1 character
- Maximum: 200 characters
- Must be trimmed (leading/trailing spaces removed)
- Cannot be only whitespace (after trimming, length > 0)
- All characters allowed (special chars, unicode, etc.)

### Description Input
- Minimum: 0 characters (optional)
- Maximum: 1000 characters
- Must be trimmed before validation
- Can be empty string
- Can be only whitespace after trimming (treated as empty)

### Task ID Input
- Must be a positive integer (> 0)
- Cannot be float, string, or negative
- If not valid format: display "Please enter a valid task ID"
- If not exists: display "Task not found with ID {id}"

### General Input Handling
- All inputs stripped of leading/trailing whitespace
- Empty lines or just whitespace treated as empty
- No maximum input length in CLI (handled by validation layer)

---

## Error Scenarios

### Scenario E1: Invalid Title Length
- User enters title with 201 characters
- Service validates and raises ValueError
- CLI catches and displays: "Error: Title must be 1-200 characters"
- Menu shown again

### Scenario E2: Task Not Found
- User tries to delete task ID 999 (doesn't exist)
- Service raises NoTaskFound with message "Task not found with ID 999"
- CLI catches and displays: "Error: Task not found with ID 999"
- Menu shown again

### Scenario E3: Invalid ID Format
- User enters "abc" when prompted for ID
- CLI tries to parse as int, fails
- CLI displays: "Error: Please enter a valid task ID"
- Menu shown again

### Scenario E4: Empty Title
- User enters empty string or only spaces for title
- Service validates and raises ValueError
- CLI displays: "Error: Title must be 1-200 characters"
- Menu shown again (title re-prompted via update flow)

---

## State Examples

### Example 1: Task Lifecycle
```
Create: Task(id=1, title="Buy milk", description="2% from store", 
             completed=False, created_at=2026-02-15 10:00:00, 
             updated_at=2026-02-15 10:00:00)

Complete: Task(id=1, title="Buy milk", description="2% from store", 
               completed=True, created_at=2026-02-15 10:00:00, 
               updated_at=2026-02-15 10:05:00)  ← updated_at changed

Update description: Task(id=1, title="Buy milk", description="2% organic", 
                         completed=True, created_at=2026-02-15 10:00:00, 
                         updated_at=2026-02-15 10:10:00)  ← updated_at changed

Delete: {removed from store}
```

### Example 2: ID Sequence
```
Task 1 created: ID=1
Task 2 created: ID=2
Task 3 created: ID=3
Task 2 deleted: Store = {1, 3}
Task 4 created: ID=4 (next sequential, not ID=2)
Task 5 created: ID=5
```

---

**CRUD Specification Approved**: All features defined with clear acceptance criteria.
