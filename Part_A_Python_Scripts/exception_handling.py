# exception_handling.py - Part A: Exception Handling Demonstration
"""
This program demonstrates comprehensive exception handling for:
- Missing JSON file
- Invalid JSON structure
- Invalid task ID operations
"""

import json
import os

TASKS_FILE = 'tasks_test.json'


def demonstrate_missing_file():
    """
    Demonstrate handling of missing JSON file.
    """
    print("\n" + "=" * 60)
    print("  DEMONSTRATION 1: Missing JSON File")
    print("=" * 60)
    
    # Delete file if it exists (for demo purposes)
    if os.path.exists(TASKS_FILE):
        os.remove(TASKS_FILE)
        print(f"✓ Removed {TASKS_FILE} for demonstration\n")
    
    print("Attempting to load tasks from non-existent file...")
    
    try:
        # Try to open non-existent file
        with open(TASKS_FILE, 'r') as f:
            tasks = json.load(f)
        print("Tasks loaded:", tasks)
    except FileNotFoundError:
        print(f"✗ Error: File '{TASKS_FILE}' not found!")
        print("  Solution: Creating new file with empty task list...")
        
        # Create new file with empty list
        with open(TASKS_FILE, 'w') as f:
            json.dump([], f, indent=4)
        
        print(f"✓ Created new {TASKS_FILE} successfully!")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")


def demonstrate_invalid_json():
    """
    Demonstrate handling of invalid JSON structure.
    """
    print("\n" + "=" * 60)
    print("  DEMONSTRATION 2: Invalid JSON Structure")
    print("=" * 60)
    
    # Create a file with invalid JSON
    print("Creating file with invalid JSON structure...\n")
    with open(TASKS_FILE, 'w') as f:
        f.write("{ invalid json content here }")
    
    print("Attempting to parse invalid JSON...")
    
    try:
        with open(TASKS_FILE, 'r') as f:
            tasks = json.load(f)
        print("Tasks loaded:", tasks)
    except json.JSONDecodeError as e:
        print(f"✗ JSON Decode Error: Invalid JSON format!")
        print(f"  Details: {e}")
        print("  Solution: Resetting file with valid JSON structure...")
        
        # Reset with valid JSON
        with open(TASKS_FILE, 'w') as f:
            json.dump([], f, indent=4)
        
        print(f"✓ File reset with valid JSON structure!")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")


def demonstrate_invalid_task_id():
    """
    Demonstrate handling of invalid task ID operations.
    """
    print("\n" + "=" * 60)
    print("  DEMONSTRATION 3: Invalid Task ID Operations")
    print("=" * 60)
    
    # Create sample tasks
    sample_tasks = [
        {'task_id': 1, 'title': 'Task 1', 'description': 'First task', 'status': 'Pending'},
        {'task_id': 2, 'title': 'Task 2', 'description': 'Second task', 'status': 'Pending'},
        {'task_id': 3, 'title': 'Task 3', 'description': 'Third task', 'status': 'Completed'}
    ]
    
    with open(TASKS_FILE, 'w') as f:
        json.dump(sample_tasks, f, indent=4)
    
    print("Sample tasks created (IDs: 1, 2, 3)\n")
    
    # Test Case 1: Non-integer task ID
    print("Test Case 1: Non-integer task ID")
    print("User input: 'abc'")
    
    try:
        task_id = int('abc')  # Simulating user input
        print(f"Task ID: {task_id}")
    except ValueError:
        print("✗ ValueError: Task ID must be a number!")
        print("  Please enter a valid integer.\n")
    
    # Test Case 2: Task ID not found
    print("Test Case 2: Task ID doesn't exist")
    print("User input: '999'\n")
    
    try:
        task_id = int('999')
        tasks = json.load(open(TASKS_FILE, 'r'))
        
        # Search for task
        task = next((t for t in tasks if t['task_id'] == task_id), None)
        
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found!")
        
        print(f"Task found: {task['title']}")
    except ValueError as e:
        print(f"✗ ValueError: {e}")
        print("  Available task IDs: 1, 2, 3\n")
    
    # Test Case 3: Negative task ID
    print("Test Case 3: Negative task ID")
    print("User input: '-5'\n")
    
    try:
        task_id = int('-5')
        
        if task_id < 1:
            raise ValueError("Task ID must be a positive number!")
        
        print(f"Task ID: {task_id}")
    except ValueError as e:
        print(f"✗ ValueError: {e}\n")
    
    # Test Case 4: Successful operation
    print("Test Case 4: Valid task ID")
    print("User input: '2'\n")
    
    try:
        task_id = int('2')
        tasks = json.load(open(TASKS_FILE, 'r'))
        
        task = next((t for t in tasks if t['task_id'] == task_id), None)
        
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found!")
        
        print(f"✓ Task found successfully!")
        print(f"  ID: {task['task_id']}")
        print(f"  Title: {task['title']}")
        print(f"  Status: {task['status']}")
    except ValueError as e:
        print(f"✗ ValueError: {e}")


def comprehensive_exception_demo():
    """
    Comprehensive function with multiple exception handlers.
    """
    print("\n" + "=" * 60)
    print("  DEMONSTRATION 4: Comprehensive Exception Handling")
    print("=" * 60)
    
    print("\nFunction: Delete task by ID with complete error handling\n")
    
    def delete_task_safe(task_id_input):
        """
        Safely delete a task with comprehensive exception handling.
        """
        try:
            # Step 1: Validate input type
            task_id = int(task_id_input)
            
            # Step 2: Validate input range
            if task_id < 1:
                raise ValueError("Task ID must be positive")
            
            # Step 3: Load tasks from file
            if not os.path.exists(TASKS_FILE):
                raise FileNotFoundError(f"Tasks file not found")
            
            with open(TASKS_FILE, 'r') as f:
                tasks = json.load(f)
            
            # Step 4: Find task
            task = next((t for t in tasks if t['task_id'] == task_id), None)
            
            if task is None:
                raise ValueError(f"Task with ID {task_id} not found")
            
            # Step 5: Delete task
            tasks.remove(task)
            
            # Step 6: Save updated tasks
            with open(TASKS_FILE, 'w') as f:
                json.dump(tasks, f, indent=4)
            
            print(f"✓ Task #{task_id} '{task['title']}' deleted successfully!")
            return True
            
        except ValueError as e:
            print(f"✗ ValueError: {e}")
            return False
        except FileNotFoundError as e:
            print(f"✗ FileNotFoundError: {e}")
            return False
        except json.JSONDecodeError:
            print(f"✗ JSONDecodeError: Invalid JSON in file")
            return False
        except PermissionError:
            print(f"✗ PermissionError: Cannot write to file")
            return False
        except Exception as e:
            print(f"✗ Unexpected error: {type(e).__name__}: {e}")
            return False
    
    # Test the function with different inputs
    print("Attempt 1: Delete task with ID 'invalid'")
    delete_task_safe('invalid')
    
    print("\nAttempt 2: Delete task with ID -1")
    delete_task_safe('-1')
    
    print("\nAttempt 3: Delete task with ID 999")
    delete_task_safe('999')
    
    print("\nAttempt 4: Delete task with ID 1")
    delete_task_safe('1')


def main():
    """
    Main function to run all demonstrations.
    """
    print("\n" + "#" * 60)
    print("#" + " " * 58 + "#")
    print("#  EXCEPTION HANDLING DEMONSTRATION - TASK MANAGEMENT  #")
    print("#" + " " * 58 + "#")
    print("#" * 60)
    
    demonstrate_missing_file()
    input("\nPress Enter to continue to next demonstration...")
    
    demonstrate_invalid_json()
    input("\nPress Enter to continue to next demonstration...")
    
    demonstrate_invalid_task_id()
    input("\nPress Enter to continue to next demonstration...")
    
    comprehensive_exception_demo()
    
    print("\n" + "=" * 60)
    print("  ALL DEMONSTRATIONS COMPLETED")
    print("=" * 60 + "\n")
    
    # Cleanup
    if os.path.exists(TASKS_FILE):
        os.remove(TASKS_FILE)
        print(f"✓ Cleaned up demo file: {TASKS_FILE}\n")


if __name__ == "__main__":
    main()