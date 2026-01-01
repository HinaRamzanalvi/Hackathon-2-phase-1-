"""
Task Management Module for the Todo Application.

This module handles all task-related operations including:
- Creating new tasks
- Retrieving tasks
- Updating tasks
- Deleting tasks
- Toggling task status
"""

from typing import List, Dict, Optional
import json


class TaskManager:
    """Manages the collection of tasks in memory."""

    def __init__(self):
        """Initialize the task manager with an empty task list."""
        self.tasks: List[Dict] = []
        self.next_id = 1

    def create_task(self, title: str, description: str) -> Dict:
        """
        Create a new task with the given title and description.

        Args:
            title: The title of the task
            description: The description of the task

        Returns:
            The created task dictionary
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")
        if not description or not description.strip():
            raise ValueError("Description cannot be empty")

        task = {
            "id": self.next_id,
            "title": title.strip(),
            "description": description.strip(),
            "status": False  # Default to incomplete
        }

        self.tasks.append(task)
        self.next_id += 1

        return task

    def get_all_tasks(self) -> List[Dict]:
        """
        Get all tasks.

        Returns:
            List of all task dictionaries
        """
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Optional[Dict]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task dictionary if found, None otherwise
        """
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update a task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if the task was updated, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty")
            task["title"] = title.strip()

        if description is not None:
            if not description or not description.strip():
                raise ValueError("Description cannot be empty")
            task["description"] = description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        self.tasks.remove(task)
        return True

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle the status of a task between complete and incomplete.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if the task status was toggled, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        task["status"] = not task["status"]
        return True