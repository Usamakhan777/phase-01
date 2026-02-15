# CLI Commands Specification

## Command Interface

### Main Menu

User sees the following prompt in a loop:

```
>>> Enter command (add/list/update/delete/complete/incomplete/exit):
```

Commands are case-insensitive. Invalid commands show error and re-display menu.

---

## Command 1: ADD

### Invocation
- User enters: `add`

### Flow
```
>>> Enter command: add
Enter title: Buy groceries
Enter description (optional): Need milk, eggs, bread
✓ Task created with ID 1
>>> Enter command:
```

### Prompts
1. `Enter title: ` (required)
   - Strip whitespace after input
   - Validate 1-200 characters
   - If invalid: "Error: Title must be 1-200 characters" → loop back to title prompt
   - If valid: proceed to description

2. `Enter description (optional): ` (optional)
   - Strip whitespace after input
   - Validate 0-1000 characters
   - If invalid: "Error: Description must be 0-1000 characters" → loop back to description prompt
   - If valid: create task

### Success Response
```
✓ Task created with ID {id}
```

### Error Responses
```
Error: Title must be 1-200 characters
Error: Description must be 0-1000 characters
```

### Returns To
- Main menu

---

## Command 2: LIST

### Invocation
- User enters: `list`

### Flow (with tasks)
```
>>> Enter command: list

=== Your Tasks ===
[1] Buy groceries (Pending)
[2] Read book (Completed)
[3] Fix website (Pending)

>>> Enter command:
```

### Flow (empty)
```
>>> Enter command: list

No tasks yet.

>>> Enter command:
```

### Display Format
- Header: `=== Your Tasks ===`
- Each task: `[{id}] {title} ({status})`
- Status: "Pending" if completed=False, "Completed" if completed=True
- Order: By ID ascending (1, 2, 3, ...)
- Blank line after list

### Empty Case
- Message: `No tasks yet.`
- Blank line after message

### Error Responses
- None expected (list always succeeds)

### Returns To
- Main menu

---

## Command 3: UPDATE

### Invocation
- User enters: `update`

### Flow
```
>>> Enter command: update
Enter task ID: 1
Enter new title (or press Enter to keep): Buy organic groceries
Enter new description (or press Enter to keep): Farmers market, not supermarket
✓ Task updated
>>> Enter command:
```

### Prompts

1. `Enter task ID: ` (required)
   - Must be positive integer
   - Must exist in Store
   - If not integer: "Error: Please enter a valid task ID" → return to menu
   - If not exists: "Error: Task not found with ID {id}" → return to menu
   - If valid: proceed to title prompt

2. `Enter new title (or press Enter to keep): ` (optional)
   - If user presses Enter (empty input): keep original title
   - If user entered string: strip whitespace, validate 1-200 characters
   - If invalid: "Error: Title must be 1-200 characters" → loop back to title prompt
   - If valid: proceed to description

3. `Enter new description (or press Enter to keep): ` (optional)
   - If user presses Enter (empty input): keep original description
   - If user entered string: strip whitespace, validate 0-1000 characters
   - If invalid: "Error: Description must be 0-1000 characters" → loop back to description prompt
   - If valid: update task

### Success Response
```
✓ Task updated
```

### Error Responses
```
Error: Please enter a valid task ID
Error: Task not found with ID {id}
Error: Title must be 1-200 characters
Error: Description must be 0-1000 characters
```

### Special Cases
- Both title and description empty: OK (no change, but updated_at still updates)
- Only title changed: description keeps original
- Only description changed: title keeps original
- Same values provided: OK (updated_at still updates)

### Returns To
- Main menu (on success or error)

---

## Command 4: DELETE

### Invocation
- User enters: `delete`

### Flow
```
>>> Enter command: delete
Enter task ID to delete: 2
✓ Task deleted
>>> Enter command:
```

### Prompts

1. `Enter task ID to delete: ` (required)
   - Must be positive integer
   - Must exist in Store
   - If not integer: "Error: Please enter a valid task ID" → return to menu
   - If not exists: "Error: Task not found with ID {id}" → return to menu
   - If valid: delete and proceed

### Success Response
```
✓ Task deleted
```

### Error Responses
```
Error: Please enter a valid task ID
Error: Task not found with ID {id}
```

### Returns To
- Main menu

---

## Command 5: COMPLETE

### Invocation
- User enters: `complete`

### Flow
```
>>> Enter command: complete
Enter task ID to mark as complete: 1
✓ Task marked as complete
>>> Enter command:
```

### Prompts

1. `Enter task ID to mark as complete: ` (required)
   - Must be positive integer
   - Must exist in Store
   - If not integer: "Error: Please enter a valid task ID" → return to menu
   - If not exists: "Error: Task not found with ID {id}" → return to menu
   - If valid: mark complete and proceed

### Success Response
```
✓ Task marked as complete
```

### Error Responses
```
Error: Please enter a valid task ID
Error: Task not found with ID {id}
```

### Comments
- If task already complete: still succeeds (idempotent)
- Updated_at always changes to current timestamp

### Returns To
- Main menu

---

## Command 6: INCOMPLETE

### Invocation
- User enters: `incomplete`

### Flow
```
>>> Enter command: incomplete
Enter task ID to mark as incomplete: 2
✓ Task marked as incomplete
>>> Enter command:
```

### Prompts

1. `Enter task ID to mark as incomplete: ` (required)
   - Must be positive integer
   - Must exist in Store
   - If not integer: "Error: Please enter a valid task ID" → return to menu
   - If not exists: "Error: Task not found with ID {id}" → return to menu
   - If valid: mark incomplete and proceed

### Success Response
```
✓ Task marked as incomplete
```

### Error Responses
```
Error: Please enter a valid task ID
Error: Task not found with ID {id}
```

### Comments
- If task already incomplete: still succeeds (idempotent)
- Updated_at always changes to current timestamp

### Returns To
- Main menu

---

## Command 7: EXIT

### Invocation
- User enters: `exit`

### Effect
- Terminate program
- No confirmation needed
- No messages shown
- All data lost (in-memory only)

### Implementation
```python
if command.lower() == 'exit':
    break  # exit run() loop
```

### Returns To
- N/A (program ends)

---

## Command 8: INVALID

### Invocation
- User enters unknown command (e.g., `help`, `status`, `delete all`)

### Flow
```
>>> Enter command: help
Unknown command. Try again.
>>> Enter command:
```

### Response
```
Unknown command. Try again.
```

### Returns To
- Main menu (same loop, re-prompt)

---

## Input Parsing Rules

### Case Insensitivity
- `ADD`, `add`, `Add`, `aDd` → all treated as `add` command
- Implementation: `command.lower() == 'add'`

### Whitespace Handling
- Leading/trailing spaces in command: `"  add  ".strip()` → `add`
- Extra spaces between fields: treat as separate input
- Empty input (just newline): show "Unknown command. Try again."

### Command Validation
- Valid commands: `add`, `list`, `update`, `delete`, `complete`, `incomplete`, `exit`
- Invalid: any other string

### Text Inputs (title, description)
- All trimmed: `input().strip()`
- No character restrictions
- Unicode/special characters allowed
- Maximum input length: handled by validation (not CLI)

### Numeric Inputs (task ID)
- Try to parse as `int(input().strip())`
- On ValueError: "Error: Please enter a valid task ID"
- On success: proceed with validation

### Optional Inputs (description, new title)
- Empty input (user presses Enter): treated as "no change" or "empty" depending on context
- Implementation: `input().strip() == ""`

---

## Error Message Format

All error messages follow pattern:
```
Error: {specific reason}
```

Examples:
```
Error: Please enter a valid task ID
Error: Task not found with ID 99
Error: Title must be 1-200 characters
Error: Description must be 0-1000 characters
```

Messages are user-friendly (no Python tracebacks).

---

## Main Loop Logic

```
while True:
    command = input(">>> Enter command (add/list/update/delete/complete/incomplete/exit): ").strip().lower()
    
    if command == 'add':
        _add_task()
    elif command == 'list':
        _list_tasks()
    elif command == 'update':
        _update_task()
    elif command == 'delete':
        _delete_task()
    elif command == 'complete':
        _complete_task()
    elif command == 'incomplete':
        _incomplete_task()
    elif command == 'exit':
        break
    else:
        print("Unknown command. Try again.")
```

---

## Output Examples

### Success: Add Task
```
>>> Enter command: add
Enter title: Buy groceries
Enter description (optional): 
✓ Task created with ID 1
>>> Enter command:
```

### Success: List (Multiple)
```
>>> Enter command: list

=== Your Tasks ===
[1] Buy groceries (Pending)
[2] Read book (Completed)

>>> Enter command:
```

### Success: List (Empty)
```
>>> Enter command: list

No tasks yet.

>>> Enter command:
```

### Success: Complete
```
>>> Enter command: complete
Enter task ID to mark as complete: 1
✓ Task marked as complete
>>> Enter command:
```

### Error: Task Not Found
```
>>> Enter command: delete
Enter task ID to delete: 999
Error: Task not found with ID 999
>>> Enter command:
```

### Error: Invalid ID Format
```
>>> Enter command: update
Enter task ID: abc
Error: Please enter a valid task ID
>>> Enter command:
```

### Error: Invalid Title Length
```
>>> Enter command: add
Enter title: 
Error: Title must be 1-200 characters
Enter title: Valid Title
Enter description (optional): 
✓ Task created with ID 1
>>> Enter command:
```

---

**CLI Commands Specification Approved**: All interactions defined unambiguously.
