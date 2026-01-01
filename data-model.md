# Data Model: In-Memory Python Console Todo Application

## Task Entity

### Fields
- **id** (integer)
  - Type: int
  - Description: Unique identifier for each task
  - Constraints: Auto-generated, sequential starting from 1, never reused
  - Validation: Must be unique, positive integer

- **title** (string)
  - Type: str
  - Description: Title of the task
  - Constraints: Required, non-empty string
  - Validation: Must be at least 1 character long

- **description** (string)
  - Type: str
  - Description: Detailed description of the task
  - Constraints: Required, non-empty string
  - Validation: Must be at least 1 character long

- **status** (boolean)
  - Type: bool
  - Description: Completion status of the task
  - Values: True (complete) or False (incomplete)
  - Default: False (incomplete)

### Relationships
- Tasks are stored in a single in-memory list
- No relationships between tasks (independent entities)

### Validation Rules
1. Title and description must not be empty strings
2. ID must be unique within the task collection
3. Status must be boolean (True/False)
4. All fields are required (no optional fields)

### State Transitions
- Status can transition from False to True (incomplete to complete)
- Status can transition from True to False (complete to incomplete)
- Title and description can be updated while preserving ID
- Tasks can be removed from the collection

### Example Task Object
```python
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs",
    "status": False
}
```

### Storage Structure
- **Collection Type**: List of task dictionaries
- **Access Pattern**: Sequential iteration for most operations
- **Lookup**: Linear search by ID (acceptable for small datasets in Phase I)
- **Size Limitations**: Limited by available memory (not a concern for Phase I)

### Operations
- **Create**: Add new task with auto-generated ID
- **Read**: Retrieve all tasks or find by ID
- **Update**: Modify title, description, or status by ID
- **Delete**: Remove task by ID
- **Toggle Status**: Change completion status by ID