"""
cli.py - Command-line interface for Todo application

This module contains the TodoCLI class which handles all user interaction,
command dispatch, and presentation of information.
"""

from src.services import TodoService, NoTaskFound


class TodoCLI:
    """
    Command-line interface for the Todo application.
    
    Manages the interactive loop, processes user commands, and displays results.
    """
    
    def __init__(self, service: TodoService) -> None:
        """
        Initialize CLI with a service instance.
        
        Args:
            service: TodoService instance for business logic
        """
        self.service = service
    
    def run(self) -> None:
        """
        Start the main command loop.
        
        Continues until user enters 'exit' command.
        Each iteration prompts for a command and dispatches to appropriate handler.
        """
        while True:
            command = input(
                ">>> Enter command (add/list/update/delete/complete/incomplete/exit): "
            ).strip().lower()
            
            if command == 'add':
                self._add_task()
            elif command == 'list':
                self._list_tasks()
            elif command == 'update':
                self._update_task()
            elif command == 'delete':
                self._delete_task()
            elif command == 'complete':
                self._complete_task()
            elif command == 'incomplete':
                self._incomplete_task()
            elif command == 'exit':
                break
            else:
                print("Unknown command. Try again.")
    
    # ========================================================================
    # Command Handlers
    # ========================================================================
    
    def _add_task(self) -> None:
        """
        Handle 'add' command.
        
        Prompts user for title and description, validates, then creates task.
        Displays confirmation on success or error message on failure.
        """
        try:
            # Get title (loop until valid)
            while True:
                title = input("Enter title: ").strip()
                if not (1 <= len(title) <= 200):
                    print("Error: Title must be 1-200 characters")
                    continue
                break
            
            # Get description (loop until valid)
            while True:
                description = input("Enter description (optional): ").strip()
                if not (0 <= len(description) <= 1000):
                    print("Error: Description must be 0-1000 characters")
                    continue
                break
            
            # Create task
            task = self.service.add_task(title, description)
            print(f"✓ Task created with ID {task.id}")
        
        except ValueError as e:
            print(f"Error: {str(e)}")
    
    def _list_tasks(self) -> None:
        """
        Handle 'list' command.
        
        Displays all tasks with their IDs, titles, and statuses.
        Shows "No tasks yet." if store is empty.
        """
        tasks = self.service.get_all_tasks()
        
        if not tasks:
            print("No tasks yet.")
            return
        
        print("\n=== Your Tasks ===")
        for task in tasks:
            status = "Completed" if task.completed else "Pending"
            print(f"[{task.id}] {task.title} ({status})")
        print()
    
    def _update_task(self) -> None:
        """
        Handle 'update' command.
        
        Prompts for task ID, new title, and new description.
        Empty values mean keep original. Updates on success.
        """
        try:
            # Get task ID (loop until valid)
            while True:
                try:
                    task_id = int(input("Enter task ID: ").strip())
                    break
                except ValueError:
                    print("Error: Please enter a valid task ID")
            
            # Check if task exists
            try:
                self.service.get_task(task_id)
            except NoTaskFound:
                print(f"Error: Task not found with ID {task_id}")
                return
            
            # Get new title (loop until valid)
            while True:
                new_title = input("Enter new title (or press Enter to keep): ").strip()
                if new_title != "" and not (1 <= len(new_title) <= 200):
                    print("Error: Title must be 1-200 characters")
                    continue
                break
            
            # Get new description (loop until valid)
            while True:
                new_description = input(
                    "Enter new description (or press Enter to keep): "
                ).strip()
                if new_description != "" and not (0 <= len(new_description) <= 1000):
                    print("Error: Description must be 0-1000 characters")
                    continue
                break
            
            # Update task
            self.service.update_task(task_id, new_title, new_description)
            print("✓ Task updated")
        
        except ValueError as e:
            print(f"Error: {str(e)}")
    
    def _delete_task(self) -> None:
        """
        Handle 'delete' command.
        
        Prompts for task ID and deletes task if found.
        """
        try:
            # Get task ID (loop until valid)
            while True:
                try:
                    task_id = int(input("Enter task ID to delete: ").strip())
                    break
                except ValueError:
                    print("Error: Please enter a valid task ID")
            
            # Delete task
            self.service.delete_task(task_id)
            print("✓ Task deleted")
        
        except NoTaskFound as e:
            print(f"Error: {str(e)}")
    
    def _complete_task(self) -> None:
        """
        Handle 'complete' command.
        
        Prompts for task ID and marks task as complete if found.
        """
        try:
            # Get task ID (loop until valid)
            while True:
                try:
                    task_id = int(input("Enter task ID to mark as complete: ").strip())
                    break
                except ValueError:
                    print("Error: Please enter a valid task ID")
            
            # Mark complete
            self.service.complete_task(task_id)
            print("✓ Task marked as complete")
        
        except NoTaskFound as e:
            print(f"Error: {str(e)}")
    
    def _incomplete_task(self) -> None:
        """
        Handle 'incomplete' command.
        
        Prompts for task ID and marks task as incomplete if found.
        """
        try:
            # Get task ID (loop until valid)
            while True:
                try:
                    task_id = int(input("Enter task ID to mark as incomplete: ").strip())
                    break
                except ValueError:
                    print("Error: Please enter a valid task ID")
            
            # Mark incomplete
            self.service.incomplete_task(task_id)
            print("✓ Task marked as incomplete")
        
        except NoTaskFound as e:
            print(f"Error: {str(e)}")
