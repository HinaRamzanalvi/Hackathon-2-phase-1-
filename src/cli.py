"""
CLI Module for the Todo Application.

This module handles all user interface interactions including:
- Displaying menus
- Getting user input
- Handling user choices
- Formatting output
"""

from tasks import TaskManager
from typing import Optional


class TodoCLI:
    """Handles the command-line interface for the todo application."""

    def __init__(self):
        """Initialize the CLI with a task manager."""
        self.task_manager = TaskManager()

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("WElCOME TO MY TODO-APP")
        print("="*40)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("-"*40)

    def get_user_choice(self) -> int:
        """
        Get and validate user menu choice.

        Returns:
            Valid menu choice (1-6)
        """
        while True:
            try:
                choice = int(input("Choose an option: "))
                if 1 <= choice <= 6:
                    return choice
                else:
                    print("Invalid option. Please choose a number between 1-6.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def handle_add_task(self):
        """Handle the task addition workflow."""
        try:
            title = input("Enter task title: ").strip()
            description = input("Enter task description: ").strip()

            task = self.task_manager.create_task(title, description)
            print(f"Task added successfully with ID: {task['id']}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view_tasks(self):
        """Display all tasks in a formatted table."""
        tasks = self.task_manager.get_all_tasks()

        if not tasks:
            print("\nNo tasks found")
            return

        # Calculate column widths
        id_width = max(4, len("ID"))
        title_width = max(10, len("Title"))
        desc_width = max(15, len("Description"))
        status_width = max(10, len("Status"))

        for task in tasks:
            id_width = max(id_width, len(str(task["id"])))
            title_width = max(title_width, len(task["title"]))
            desc_width = max(desc_width, len(task["description"]))
            status_width = max(status_width, len("Complete" if task["status"] else "Incomplete"))

        # Limit maximum width for better readability
        title_width = min(title_width, 30)
        desc_width = min(desc_width, 40)

        # Print header
        print(f"\n{'ID':<{id_width}}  {'Title':<{title_width}}  {'Description':<{desc_width}}  {'Status':<{status_width}}")
        print(f"{'-'*id_width}  {'-'*title_width}  {'-'*desc_width}  {'-'*status_width}")

        # Print tasks
        for task in tasks:
            status = "Complete" if task["status"] else "Incomplete"
            title = task["title"][:title_width]
            description = task["description"][:desc_width]
            print(f"{task['id']:<{id_width}}  {title:<{title_width}}  {description:<{desc_width}}  {status:<{status_width}}")

    def handle_update_task(self):
        """Handle the task update workflow."""
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Please enter a valid integer ID.")
            return

        # Check if task exists
        existing_task = self.task_manager.get_task_by_id(task_id)
        if not existing_task:
            print(f"Task with ID {task_id} not found.")
            return

        # Get new title (if provided)
        new_title_input = input(f"Enter new title (press Enter to skip, current: {existing_task['title']}): ")
        new_title = new_title_input.strip() if new_title_input.strip() else None

        # Get new description (if provided)
        new_desc_input = input(f"Enter new description (press Enter to skip, current: {existing_task['description']}): ")
        new_description = new_desc_input.strip() if new_desc_input.strip() else None

        try:
            success = self.task_manager.update_task(task_id, new_title, new_description)
            if success:
                print("Task updated successfully")
            else:
                print(f"Task with ID {task_id} not found.")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_delete_task(self):
        """Handle the task deletion workflow."""
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Please enter a valid integer ID.")
            return

        success = self.task_manager.delete_task(task_id)
        if success:
            print("Task deleted successfully")
        else:
            print(f"Task with ID {task_id} not found.")

    def handle_toggle_status(self):
        """Handle the task status toggle workflow."""
        try:
            task_id = int(input("Enter task ID to toggle status: "))
        except ValueError:
            print("Please enter a valid integer ID.")
            return

        success = self.task_manager.toggle_task_status(task_id)
        if success:
            print("Task status updated successfully")
        else:
            print(f"Task with ID {task_id} not found.")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Application!")
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.handle_add_task()
            elif choice == 2:
                self.handle_view_tasks()
            elif choice == 3:
                self.handle_update_task()
            elif choice == 4:
                self.handle_delete_task()
            elif choice == 5:
                self.handle_toggle_status()
            elif choice == 6:
                print("Goodbye!")
                break