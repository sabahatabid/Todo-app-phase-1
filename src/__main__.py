"""Entry point for the todo application.

Allows running the application via:
  python -m src <command> [arguments]

This avoids the RuntimeWarning from module reloading.
"""

from src.cli.main import main

if __name__ == "__main__":
    main()
