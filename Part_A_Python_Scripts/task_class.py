# task_class.py - Part A: Object-Oriented Programming
"""
Task Class - Demonstrates OOP concepts including:
- Encapsulation (attributes)
- Methods (behaviors)
- Object creation and manipulation
"""


class Task:
    """
    Task class representing a single task.
    
    Attributes:
        task_id (int): Unique identifier for the task
        title (str): Task title/name
        description (str): Detailed task description
        status (str): Current status ('Pending' or 'Completed')
    """
    
    def __init__(self, task_id, title, description, status='Pending'):
        """
        Initialize a new Task object.
        
        Args:
            task_id (int): Unique task identifier
            title (str): Task title
            description (str): Task description
            status (str): Initial status (default: 'Pending')
        """
        self.task_id = task_id
        self.title = title
        self.description = description
        self.status = status
    
    def mark_completed(self):
        """
        Mark the task as completed.
        Changes status from 'Pending' to 'Completed'.
        """
        self.status = 'Completed'
        print(f"✓ Task #{self.task_id} marked as completed!")
    
    def update_description(self, new_desc):
        """
        Update the task description.
        
        Args:
            new_desc (str): New description text
        """
        if new_desc and new_desc.strip():
            old_desc = self.description
            self.description = new_desc.strip()
            print(f"✓ Task #{self.task_id} description updated!")
            print(f"  Old: {old_desc}")
            print(f"  New: {self.description}")
        else:
            print("✗ Error: Description cannot be empty!")
    
    def display_task_info(self):
        """
        Display complete task information in formatted output.
        """
        print("=" * 60)
        print(f"  Task ID: {self.task_id}")
        print(f"  Title: {self.title}")
        print(f"  Description: {self.description}")
        print(f"  Status: {self.status}")
        print("=" * 60)
    
    def to_dict(self):
        """
        Convert Task object to dictionary for JSON serialization.
        
        Returns:
            dict: Task data as dictionary
        """
        return {
            'task_id': self.task_id,
            'title': self.title,
            'description': self.description,
            'status': self.status
        }
    
    def __str__(self):
        """String representation of Task object."""
        return f"Task({self.task_id}: {self.title} - {self.status})"
    
    def __repr__(self):
        """Official string representation of Task object."""
        return f"Task(task_id={self.task_id}, title='{self.title}', status='{self.status}')"


# ============================================================================
# DEMONSTRATION: Creating and using Task objects
# ============================================================================

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("  TASK MANAGEMENT SYSTEM - OOP DEMONSTRATION")
    print("=" * 60)
    
    # Creating multiple Task objects
    print("\n--- Creating Task Objects ---\n")
    
    task1 = Task(1, "Complete Assignment 3", 
                 "Finish Full Stack Development Assignment with Flask", 
                 "Pending")
    
    task2 = Task(2, "Study Python OOP", 
                 "Review classes, objects, and methods in Python", 
                 "Pending")
    
    task3 = Task(3, "Practice Exception Handling", 
                 "Implement try-except blocks for error management", 
                 "Pending")
    
    print("✓ Created 3 task objects successfully!\n")
    
    # Display initial task information
    print("\n--- Initial Tasks ---\n")
    task1.display_task_info()
    task2.display_task_info()
    task3.display_task_info()
    
    # Demonstrate methods
    print("\n\n--- Performing Operations ---\n")
    
    # 1. Mark task as completed
    print("1. Marking Task 1 as completed:")
    task1.mark_completed()
    
    # 2. Update description
    print("\n2. Updating Task 2 description:")
    task2.update_description("Master Flask routing, templates, and Jinja2")
    
    # 3. Try updating with empty description (error handling)
    print("\n3. Attempting to update with empty description:")
    task2.update_description("")
    
    # 4. Mark another task completed
    print("\n4. Marking Task 3 as completed:")
    task3.mark_completed()
    
    # Display updated information
    print("\n\n--- Updated Tasks ---\n")
    task1.display_task_info()
    task2.display_task_info()
    task3.display_task_info()
    
    # Convert to dictionary (useful for JSON storage)
    print("\n--- Task as Dictionary (for JSON storage) ---\n")
    print("Task 1 as dict:")
    print(task1.to_dict())
    
    # Using __str__ and __repr__
    print("\n--- String Representations ---\n")
    print(f"str(task1): {str(task1)}")
    print(f"repr(task1): {repr(task1)}")
    
    # Creating a list of tasks
    print("\n--- Task List ---\n")
    all_tasks = [task1, task2, task3]
    print("All tasks:")
    for i, task in enumerate(all_tasks, 1):
        print(f"  {i}. {task}")
    
    print("\n" + "=" * 60)
    print("  DEMONSTRATION COMPLETE")
    print("=" * 60 + "\n")