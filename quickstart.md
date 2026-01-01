# Quickstart Guide: In-Memory Python Console Todo Application

## Prerequisites
- Python 3.13 or higher
- UV package manager

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd evolution-of-todo-phase1
   ```

2. **Create virtual environment using UV**
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Verify Python version**
   ```bash
   python --version
   ```
   Ensure you have Python 3.13 or higher.

## Running the Application

1. **Navigate to the src directory**
   ```bash
   cd src
   ```

2. **Run the application**
   ```bash
   python main.py
   ```

3. **Follow the on-screen menu prompts**
   - Choose options 1-6 to perform different operations
   - Enter required information when prompted
   - The application will continue running until you select "Exit"

## Basic Usage

1. **Add a Task** (Option 1)
   - Enter a title and description when prompted
   - The system will assign a unique ID automatically

2. **View All Tasks** (Option 2)
   - Displays all tasks in a table format
   - Shows ID, Title, Description, and Status

3. **Update a Task** (Option 3)
   - Enter the task ID you want to update
   - Optionally provide a new title and/or description

4. **Delete a Task** (Option 4)
   - Enter the task ID you want to delete
   - The task will be permanently removed

5. **Mark Task Complete/Incomplete** (Option 5)
   - Enter the task ID
   - The status will toggle between complete/incomplete

6. **Exit** (Option 6)
   - Safely exits the application

## Troubleshooting

**Issue**: "Command 'uv' not found"
**Solution**: Install UV package manager with `pip install uv`

**Issue**: Python version too old
**Solution**: Install Python 3.13 or higher from python.org

**Issue**: Module not found
**Solution**: Ensure you're in the src directory when running the application