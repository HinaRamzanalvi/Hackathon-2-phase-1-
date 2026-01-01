# Evolution of Todo - Phase I

A simple in-memory console-based todo application built using Python, demonstrating spec-driven development with Claude Code.

## Overview

This is Phase I of the "Evolution of Todo" project, focusing on creating a clean, well-architected command-line todo application. The application allows users to manage tasks through a simple menu-driven interface with the following features:

1. Add new tasks
2. View all tasks
3. Update existing tasks
4. Delete tasks
5. Mark tasks as complete/incomplete

## Prerequisites

- Python 3.13 or higher
- UV package manager

## Setup Instructions

1. **Install UV package manager** (if not already installed):
   ```bash
   pip install uv
   ```

2. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd evolution-of-todo-phase1
   ```

3. **Create and activate virtual environment**:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

4. **Verify Python version**:
   ```bash
   python --version
   ```
   Ensure you have Python 3.13 or higher.

## Running the Application

1. **Navigate to the src directory**:
   ```bash
   cd src
   ```

2. **Run the application**:
   ```bash
   python main.py
   ```

3. **Follow the on-screen menu prompts** to interact with the todo application.

## Features

- **Add Task**: Create new tasks with titles and descriptions
- **View Tasks**: Display all tasks in a formatted table
- **Update Task**: Modify existing task titles or descriptions
- **Delete Task**: Remove tasks from the list
- **Toggle Status**: Mark tasks as complete or incomplete
- **Error Handling**: Graceful handling of invalid inputs

## Project Structure

```
evolution-of-todo-phase1/
├── Constitution.md
├── PLAN.md
├── README.md
├── CLAUDE.md
├── specs-history/
│   └── spec-v1.md
└── src/
    ├── __init__.py
    ├── main.py
    ├── tasks.py
    └── cli.py
```

## Development

This project was developed using spec-driven development methodology with Claude Code. All implementation code was generated from specifications without manual coding.

## Next Steps

For continued development with Claude Code, see `CLAUDE.md` for instructions on how to extend this application using AI-assisted development.