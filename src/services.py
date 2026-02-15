"""
services.py - Business logic and data persistence layer

This module contains:
- Store: In-memory container for tasks with ID management
- TodoService: Business logic for task operations
- Custom exceptions for error handling
"""

from datetime import datetime
from typing import List, Dict

from src.models import Task


# ============================================================================
# Custom Exceptions
# ============================================================================

class NoTaskFound(Exception):
    """Raised when a task with the specified ID does not exist."""
    
    def __init__(self, task_id: int) -> None:
        """
        Initialize exception with task ID.
        
        Args:
            task_id: The ID that was not found
        """
        self.task_id = task_id
        super().__init__(f"Task not found with ID {task_id}")


class InvalidOperation(Exception):
    """Raised when an operation violates business logic constraints."""
    pass


# ============================================================================
# Store Class
# ============================================================================

class Store:
    """
    In-memory storage for tasks.
    
    Manages a dictionary of tasks and handles auto-incrementing IDs.
    This class provides the persistence layer (non-persistent in Phase 1).
    """
    
    def __init__(self) -> None:
        """Initialize empty store and ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._id_counter: int = 0
    
    def get_next_id(self) -> int:
        """
        Generate and return the next task ID.
        
        IDs are auto-incrementing integers starting from 1.
        They are never reused, even after task deletion.
        
        Returns:
            Next available ID
        """
        self._id_counter += 1
        return self._id_counter
    
    def add(self, task: Task) -> Task:
        """
        Add a task to the store.
        
        Args:
            task: Task object to add
        
        Returns:
            The task that was added
        """
        self._tasks[task.id] = task
        return task
    
    def get(self, task_id: int) -> Task:
        """
        Retrieve a task by ID.
        
        Args:
            task_id: ID of task to retrieve
        
        Returns:
            The Task object
        
        Raises:
            KeyError: If task_id does not exist
        """
        return self._tasks[task_id]
    
    def get_all(self) -> List[Task]:
        """
        Retrieve all tasks, sorted by ID.
        
        Returns:
            List of Task objects in ascending ID order (empty list if no tasks)
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)
    
    def update(self, task: Task) -> Task:
        """
        Update an existing task with a new Task object.
        
        Args:
            task: Updated Task object (must have existing ID)
        
        Returns:
            The updated Task object
        
        Note:
            Assumes task.id already exists in store
        """
        self._tasks[task.id] = task
        return task
    
    def delete(self, task_id: int) -> None:
        """
        Delete a task by ID.
        
        Args:
            task_id: ID of task to delete
        
        Raises:
            KeyError: If task_id does not exist
        """
        del self._tasks[task_id]
    
    def exists(self, task_id: int) -> bool:
        """
        Check if a task exists.
        
        Args:
            task_id: ID to check
        
        Returns:
            True if task exists, False otherwise
        """
        return task_id in self._tasks


# ============================================================================
# TodoService Class
# ============================================================================

class TodoService:
    """
    Service layer containing business logic for task operations.
    
    All validation and business rules are enforced here.
    This layer is independent of the CLI interface.
    """
    
    def __init__(self, store: Store) -> None:
        """
        Initialize service with a store instance.
        
        Args:
            store: Store instance to use for persistence
        """
        self.store = store
    
    def add_task(self, title: str, description: str) -> Task:
        """
        Create a new task and add to store.
        
        Args:
            title: Task title (will be stripped and validated: 1-200 chars)
            description: Task description (will be stripped and validated: 0-1000 chars)
        
        Returns:
            Created Task object with assigned ID
        
        Raises:
            ValueError: If title/description validation fails
        """
        # Validate inputs
        title = title.strip()
        description = description.strip()
        
        if not (1 <= len(title) <= 200):
            raise ValueError("Title must be 1-200 characters")
        
        if not (0 <= len(description) <= 1000):
            raise ValueError("Description must be 0-1000 characters")
        
        # Create task
        task_id = self.store.get_next_id()
        now = datetime.now()
        
        task = Task(
            id=task_id,
            title=title,
            description=description,
            completed=False,
            created_at=now,
            updated_at=now
        )
        
        # Add to store and return
        return self.store.add(task)
    
    def get_task(self, task_id: int) -> Task:
        """
        Retrieve a task by ID.
        
        Args:
            task_id: ID of task to retrieve
        
        Returns:
            The Task object
        
        Raises:
            NoTaskFound: If task does not exist
        """
        try:
            return self.store.get(task_id)
        except KeyError:
            raise NoTaskFound(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.
        
        Returns:
            List of Task objects sorted by ID (empty list if no tasks)
        """
        return self.store.get_all()
    
    def update_task(self, task_id: int, title: str, description: str) -> Task:
        """
        Update a task's title and/or description.
        
        Args:
            task_id: ID of task to update
            title: New title (empty string means keep original)
            description: New description (empty string means keep original)
        
        Returns:
            Updated Task object
        
        Raises:
            NoTaskFound: If task does not exist
            ValueError: If new values fail validation
        """
        # Get original task
        original = self.get_task(task_id)
        
        # Strip inputs
        title = title.strip()
        description = description.strip()
        
        # Validate new title (if provided)
        if title == "":
            new_title = original.title
        else:
            if not (1 <= len(title) <= 200):
                raise ValueError("Title must be 1-200 characters")
            new_title = title
        
        # Validate new description (if provided)
        if description == "":
            new_description = original.description
        else:
            if not (0 <= len(description) <= 1000):
                raise ValueError("Description must be 0-1000 characters")
            new_description = description
        
        # Create updated task
        updated_task = Task(
            id=original.id,
            title=new_title,
            description=new_description,
            completed=original.completed,
            created_at=original.created_at,
            updated_at=datetime.now()
        )
        
        # Save and return
        return self.store.update(updated_task)
    
    def delete_task(self, task_id: int) -> None:
        """
        Delete a task by ID.
        
        Args:
            task_id: ID of task to delete
        
        Raises:
            NoTaskFound: If task does not exist
        """
        try:
            self.store.delete(task_id)
        except KeyError:
            raise NoTaskFound(task_id)
    
    def complete_task(self, task_id: int) -> Task:
        """
        Mark a task as complete.
        
        Args:
            task_id: ID of task to mark complete
        
        Returns:
            Updated Task object
        
        Raises:
            NoTaskFound: If task does not exist
        """
        original = self.get_task(task_id)
        
        completed_task = Task(
            id=original.id,
            title=original.title,
            description=original.description,
            completed=True,
            created_at=original.created_at,
            updated_at=datetime.now()
        )
        
        return self.store.update(completed_task)
    
    def incomplete_task(self, task_id: int) -> Task:
        """
        Mark a task as incomplete.
        
        Args:
            task_id: ID of task to mark incomplete
        
        Returns:
            Updated Task object
        
        Raises:
            NoTaskFound: If task does not exist
        """
        original = self.get_task(task_id)
        
        incomplete_task = Task(
            id=original.id,
            title=original.title,
            description=original.description,
            completed=False,
            created_at=original.created_at,
            updated_at=datetime.now()
        )
        
        return self.store.update(incomplete_task)
