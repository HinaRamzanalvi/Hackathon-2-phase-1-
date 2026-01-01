# Specification v1: In-Memory Console Todo Application

## Overview
A simple in-memory command-line todo app with exactly 5 features. The application runs in a console environment and maintains all tasks in memory without any persistence. Users interact with the application through a menu-driven interface that allows them to manage their tasks.

## Data Model
- **Task structure**: Each task has the following fields:
  - `id`: Integer, unique identifier auto-generated for each task
  - `title`: String, required non-empty title of the task
  - `description`: String, required non-empty description of the task
  - `status`: Boolean, indicates whether the task is complete (True) or incomplete (False)
- **Storage**: Tasks are stored in an in-memory list/array within the application
- **ID generation**: Auto-increment integer starting from 1, incremented with each new task

## Features

### 1. Add Task
- **User story**: As a user, I want to add a new task to my todo list so that I can keep track of things I need to do.
- **Input requirements**: User must provide a title (non-empty string) and description (non-empty string)
- **Success behavior**: Creates a new task with the next available ID, sets status to incomplete by default, adds to the task list, and displays a success message with the new task ID
- **Example console interaction**:
  ```
  Choose an option: 1
  Enter task title: Buy groceries
  Enter task description: Milk, bread, eggs
  Task added successfully with ID: 1
  ```

### 2. View All Tasks
- **User story**: As a user, I want to see all my tasks so that I can understand what I need to do.
- **Display format**: Display tasks in a readable table format with aligned columns
- **Required fields to show**: ID, Title, Description, Status (show as "Complete" or "Incomplete")
- **Empty list handling**: If no tasks exist, display "No tasks found"
- **Example output**:
  ```
  Choose an option: 2
  ID    Title           Description          Status
  --    -----           -----------          ------
  1     Buy groceries   Milk, bread, eggs    Incomplete
  2     Finish report   Complete section 3   Complete
  ```

### 3. Update Task
- **User story**: As a user, I want to update the title and/or description of an existing task so that I can keep my task information current.
- **Input**: Task ID (integer), new title (optional string), new description (optional string)
- **Validation**: The ID must exist in the task list
- **Success cases**: Update the specified fields of the task and display success message
- **Error cases**: Display error message if ID doesn't exist
- **Example interaction**:
  ```
  Choose an option: 3
  Enter task ID to update: 1
  Enter new title (press Enter to skip): Buy weekly groceries
  Enter new description (press Enter to skip): Milk, bread, eggs, fruits
  Task updated successfully
  ```

### 4. Delete Task
- **User story**: As a user, I want to remove a task from my list so that I can keep my todo list clean and focused.
- **Input**: Task ID (integer)
- **Confirmation**: No confirmation required
- **Validation and error handling**: Display error if ID doesn't exist
- **Example**:
  ```
  Choose an option: 4
  Enter task ID to delete: 1
  Task deleted successfully
  ```

### 5. Mark Task as Complete/Incomplete
- **User story**: As a user, I want to mark a task as complete or incomplete so that I can track my progress.
- **Input**: Task ID (integer)
- **Behavior**: Toggle the current status of the task (if complete, make incomplete; if incomplete, make complete)
- **Validation and error messages**: Display error if ID doesn't exist
- **Example**:
  ```
  Choose an option: 5
  Enter task ID to toggle status: 2
  Task status updated successfully
  ```

## Application Flow
- **Interactive command loop**: Application runs in a continuous loop until user chooses to exit
- **Menu options**:
  1. Add Task
  2. View All Tasks
  3. Update Task
  4. Delete Task
  5. Mark Task Complete/Incomplete
  6. Exit
- **Prompt**: Application displays "Choose an option: " after each operation
- **Loop behavior**: After each operation (success or error), return to the main menu prompt

## Error Handling Requirements
- **Invalid menu choice**: Display "Invalid option. Please choose a number between 1-6." and return to main menu
- **Non-integer ID**: Display "Please enter a valid integer ID." and return to main menu
- **Non-existent ID**: Display "Task with ID [X] not found." and return to main menu
- **Empty title/description**: Display "Title and description cannot be empty." and return to main menu
- **Application stability**: Application must never crash regardless of user input
- **Error recovery**: After any error, return to the main menu prompt

## Non-Functional Requirements
- **Technology**: Use only standard Python library (no third-party packages)
- **Code structure**: Separate modules recommended (e.g., task management logic vs CLI interface)
- **Code quality**: Follow clean code principles - meaningful names, single responsibility, readability, maintainability
- **Project structure**: Source code will be organized in /src/ directory

## Example Full Session
```
Choose an option: 1
Enter task title: Buy groceries
Enter task description: Need to buy milk, bread, eggs
Task added successfully with ID: 1

Choose an option: 1
Enter task title: Finish project
Enter task description: Complete the final report
Task added successfully with ID: 2

Choose an option: 2
ID    Title           Description              Status
--    -----           -----------              ------
1     Buy groceries   Need to buy milk, bread, eggs  Incomplete
2     Finish project  Complete the final report     Incomplete

Choose an option: 3
Enter task ID to update: 1
Enter new title (press Enter to skip): Buy weekly groceries
Enter new description (press Enter to skip):
Task updated successfully

Choose an option: 5
Enter task ID to toggle status: 1
Task status updated successfully

Choose an option: 4
Enter task ID to delete: 2
Task deleted successfully

Choose an option: 2
ID    Title                Description              Status
--    -----                -----------              ------
1     Buy weekly groceries Need to buy milk, bread, eggs  Complete

Choose an option: 6
Goodbye!
```