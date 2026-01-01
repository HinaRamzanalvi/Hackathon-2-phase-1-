# Internal API Contracts: Todo Application

## Task Management Module (tasks.py)

### create_task(title: str, description: str) -> dict
- **Purpose**: Creates a new task with auto-generated ID
- **Input**: title (non-empty string), description (non-empty string)
- **Output**: Task dictionary with id, title, description, status
- **Side effects**: Adds task to in-memory list
- **Error conditions**: Invalid input parameters

### get_all_tasks() -> list
- **Purpose**: Retrieves all tasks from memory
- **Input**: None
- **Output**: List of all task dictionaries
- **Side effects**: None
- **Error conditions**: None

### get_task_by_id(task_id: int) -> dict or None
- **Purpose**: Finds a task by its ID
- **Input**: task_id (integer)
- **Output**: Task dictionary if found, None otherwise
- **Side effects**: None
- **Error conditions**: Task ID not found

### update_task(task_id: int, title: str = None, description: str = None) -> bool
- **Purpose**: Updates task title and/or description
- **Input**: task_id (integer), optional title and description
- **Output**: True if successful, False if task not found
- **Side effects**: Modifies existing task
- **Error conditions**: Task ID not found

### delete_task(task_id: int) -> bool
- **Purpose**: Removes a task from memory
- **Input**: task_id (integer)
- **Output**: True if successful, False if task not found
- **Side effects**: Removes task from in-memory list
- **Error conditions**: Task ID not found

### toggle_task_status(task_id: int) -> bool
- **Purpose**: Toggles the completion status of a task
- **Input**: task_id (integer)
- **Output**: True if successful, False if task not found
- **Side effects**: Changes task status from True/False or False/True
- **Error conditions**: Task ID not found

## CLI Module (cli.py)

### display_menu() -> None
- **Purpose**: Shows the main menu options
- **Input**: None
- **Output**: Prints menu to console
- **Side effects**: None
- **Error conditions**: None

### get_user_choice() -> int
- **Purpose**: Gets and validates user menu choice
- **Input**: None (reads from stdin)
- **Output**: Valid menu choice (1-6)
- **Side effects**: Prompts user for input
- **Error conditions**: Invalid input provided

### handle_add_task() -> None
- **Purpose**: Handles the task addition workflow
- **Input**: None (reads from stdin)
- **Output**: None (may print success/error message)
- **Side effects**: Creates new task
- **Error conditions**: Invalid user input

### handle_view_tasks() -> None
- **Purpose**: Displays all tasks in formatted table
- **Input**: None
- **Output**: Prints task list to console
- **Side effects**: None
- **Error conditions**: None

### handle_update_task() -> None
- **Purpose**: Handles the task update workflow
- **Input**: None (reads from stdin)
- **Output**: None (may print success/error message)
- **Side effects**: Updates existing task
- **Error conditions**: Invalid input or task not found

### handle_delete_task() -> None
- **Purpose**: Handles the task deletion workflow
- **Input**: None (reads from stdin)
- **Output**: None (may print success/error message)
- **Side effects**: Deletes existing task
- **Error conditions**: Invalid input or task not found

### handle_toggle_status() -> None
- **Purpose**: Handles the task status toggle workflow
- **Input**: None (reads from stdin)
- **Output**: None (may print success/error message)
- **Side effects**: Toggles task status
- **Error conditions**: Invalid input or task not found