"""
models.py - Data models for Todo application

This module defines the Task dataclass used throughout the application.
Tasks are immutable (frozen) to prevent accidental modifications and ensure
consistency with the specification.
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Task:
    """
    Immutable data class representing a todo task.
    
    Attributes:
        id: Unique identifier (auto-generated, never reused)
        title: Task name (1-200 characters)
        description: Task details (0-1000 characters, optional)
        completed: Whether the task is marked complete
        created_at: Timestamp of task creation (immutable)
        updated_at: Timestamp of last modification
    
    Note:
        This class is frozen (immutable) to ensure data integrity.
        Modifications create new Task instances, preserving the original.
    """
    
    id: int
    title: str
    description: str
    completed: bool
    created_at: datetime
    updated_at: datetime
