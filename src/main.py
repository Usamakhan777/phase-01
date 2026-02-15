#!/usr/bin/env python3
"""
main.py - Main entry point for Todo application

Bootstraps the application by creating service and CLI instances,
then starts the interactive command loop.
"""

from src.services import Store, TodoService
from src.cli import TodoCLI


def main() -> None:
    """
    Initialize and start the Todo application.
    
    Creates a store, service, CLI instance, and starts the interactive loop.
    """
    # Create store (in-memory persistence)
    store = Store()
    
    # Create service (business logic)
    service = TodoService(store)
    
    # Create CLI (user interface)
    cli = TodoCLI(service)
    
    # Start interactive loop
    cli.run()


if __name__ == "__main__":
    main()
