"""
Main Entry Point for the Todo Application.

This module initializes and runs the command-line interface for the todo application.
"""

from cli import TodoCLI


def main():
    """Main function to run the todo application."""
    app = TodoCLI()
    app.run()


if __name__ == "__main__":
    main()