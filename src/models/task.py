"""Task model for the todo application.

Defines the Task data structure representing a single todo item with ID, title, and completion status.
"""


class Task:
    """Represents a single todo item.
    
    Attributes:
        id: Unique integer identifier for the task.
        title: Task description (string).
        completed: Boolean flag indicating completion status (default: False).
    """
    
    def __init__(self, task_id: int, title: str, completed: bool = False) -> None:
        """Initialize a Task object.
        
        Args:
            task_id: Unique integer ID for the task.
            title: Task description (string).
            completed: Boolean flag; defaults to False.
        """
        self.id: int = task_id
        self.title: str = title
        self.completed: bool = completed
    
    def __repr__(self) -> str:
        """Return string representation of the task.
        
        Returns:
            Formatted string: [ID] Title — Status
            Example: [1] Buy milk — Incomplete
        """
        status = "Complete" if self.completed else "Incomplete"
        return f"[{self.id}] {self.title} — {status}"
    
    def to_dict(self) -> dict:
        """Convert Task to dictionary for JSON serialization.
        
        Returns:
            Dictionary with keys: id, title, completed
        """
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed
        }
    
    @staticmethod
    def from_dict(data: dict) -> "Task":
        """Create Task from dictionary (deserialization).
        
        Args:
            data: Dictionary with keys: id, title, completed
        
        Returns:
            Task object
        """
        return Task(
            task_id=data["id"],
            title=data["title"],
            completed=data.get("completed", False)
        )
