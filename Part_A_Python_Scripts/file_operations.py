# file_operations.py - Part A: Data Handling & File Operations
"""
This program manages tasks stored in a JSON file.
Demonstrates CRUD operations with proper exception handling.
"""

import json
import os

TASKS_FILE = 'tasks_demo.json'


def load_tasks():
    """Load tasks from JSON file with exception handling."""
    try:
        if os.path.exists(TASKS_FILE):
            with open(TASKS_FILE, 'r') as f:
                return json.load(f)
        else:
            print(f"Warning: {TASKS_FILE} not found. Creating new file.")
            return []
    except json.JSONDecodeError:
        print("Error: Invalid JSON structure. Returning empty list.")
        return []
    except Exception as e:
        print(f"Unexpected error loading tasks: {e}")
        return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    try:
        with open(TASKS_FILE, 'w') as f:
            json.dump(tasks, f, indent=4)
        print("Tasks saved successfully!")
        return True
    except Exception as e:
        print(f"Error saving tasks: {e}")
        return False


def get_next_id(tasks):
    """Generate next available task ID."""
    if not tasks:
        return 1
    return max(task['task_id'] for task in tasks) + 1


def add_task():
    """Add a new task."""
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()
    description = input("Enter task description: ").strip()
    
    if not title:
        print("Error: Title cannot be empty!")
        return
    
    tasks = load_tasks()
    new_task = {
        'task_id': get_next_id(tasks),
        'title': title,
        'description': description,
        'status': 'Pending'
    }
    
    tasks.append(new_task)
    if save_tasks(tasks):
        print(f"Task added successfully with ID: {new_task['task_id']}")


def view_all_tasks():
    """View all tasks."""
    print("\n--- All Tasks ---")
    tasks = load_tasks()
    
    if not tasks:
        print("No tasks found.")
        return
    
    for task in tasks:
        print(f"\nID: {task['task_id']}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Status: {task['status']}")
        print("-" * 40)


def update_task_status():
    """Update task status by ID."""
    print("\n--- Update Task Status ---")
    
    try:
        task_id = int(input("Enter task ID to update: "))
        tasks = load_tasks()
        
        # Find task
        task = next((t for t in tasks if t['task_id'] == task_id), None)
        
        if not task:
            print(f"Error: Task with ID {task_id} not found!")
            return
        
        print(f"\nCurrent Status: {task['status']}")
        new_status = input("Enter new status (Pending/Completed): ").strip()
        
        if new_status in ['Pending', 'Completed']:
            task['status'] = new_status
            if save_tasks(tasks):
                print(f"Task #{task_id} status updated to '{new_status}'!")
        else:
            print("Invalid status. Use 'Pending' or 'Completed'.")
            
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
    except Exception as e:
        print(f"Error updating task: {e}")


def delete_task():
    """Delete a task by ID."""
    print("\n--- Delete Task ---")
    
    try:
        task_id = int(input("Enter task ID to delete: "))
        tasks = load_tasks()
        
        # Find task
        task = next((t for t in tasks if t['task_id'] == task_id), None)
        
        if not task:
            print(f"Error: Task with ID {task_id} not found!")
            return
        
        print(f"\nTask to delete: {task['title']}")
        confirm = input("Are you sure? (yes/no): ").lower()
        
        if confirm == 'yes':
            tasks.remove(task)
            if save_tasks(tasks):
                print(f"Task #{task_id} deleted successfully!")
        else:
            print("Deletion cancelled.")
            
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
    except Exception as e:
        print(f"Error deleting task: {e}")


def main():
    """Main program loop."""
    print("=" * 50)
    print("  TASK MANAGEMENT SYSTEM - FILE OPERATIONS DEMO")
    print("=" * 50)
    
    while True:
        print("\n\nMenu:")
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Update task status")
        print("4. Delete a task")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            add_task()
        elif choice == '2':
            view_all_tasks()
        elif choice == '3':
            update_task_status()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print("\nThank you for using Task Management System!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()