# app.py - Flask Task Management Application
"""
Task Manager Web Application
This Flask application implements a complete CRUD system for managing tasks.
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Path to JSON file for task storage
TASKS_FILE = 'tasks.json'


def load_tasks():
    """
    Load tasks from JSON file with exception handling.
    Returns empty list if file doesn't exist or is invalid.
    """
    try:
        if os.path.exists(TASKS_FILE):
            with open(TASKS_FILE, 'r') as f:
                return json.load(f)
        return []
    except json.JSONDecodeError:
        print("Error: Invalid JSON structure in tasks.json")
        return []
    except Exception as e:
        print(f"Error loading tasks: {e}")
        return []


def save_tasks(tasks):
    """
    Save tasks to JSON file with proper formatting.
    """
    try:
        with open(TASKS_FILE, 'w') as f:
            json.dump(tasks, f, indent=4)
        return True
    except Exception as e:
        print(f"Error saving tasks: {e}")
        return False


def get_next_id(tasks):
    """
    Generate next available task ID.
    """
    if not tasks:
        return 1
    return max(task['task_id'] for task in tasks) + 1


@app.route('/')
def index():
    """
    Home page route - displays welcome message and navigation.
    """
    return render_template('index.html')


@app.route('/add', methods=['GET', 'POST'])
def add_task():
    """
    Add task route - handles both form display and submission.
    GET: Display add task form
    POST: Process new task and save to JSON
    """
    if request.method == 'POST':
        try:
            # Get form data
            title = request.form.get('title', '').strip()
            description = request.form.get('description', '').strip()
            
            # Validate input
            if not title:
                flash('Title is required!', 'error')
                return redirect(url_for('add_task'))
            
            # Load existing tasks
            tasks = load_tasks()
            
            # Create new task with auto-generated ID
            new_task = {
                'task_id': get_next_id(tasks),
                'title': title,
                'description': description,
                'status': 'Pending',
                'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            # Add and save
            tasks.append(new_task)
            if save_tasks(tasks):
                flash(f'Task "{title}" added successfully!', 'success')
                return redirect(url_for('view_tasks'))
            else:
                flash('Error saving task. Please try again.', 'error')
                
        except Exception as e:
            flash(f'Error adding task: {str(e)}', 'error')
    
    return render_template('add.html')


@app.route('/tasks')
def view_tasks():
    """
    View tasks route - displays all tasks with optional filtering.
    Query parameter 'filter' can be 'Pending' or 'Completed'
    """
    try:
        tasks = load_tasks()
        filter_status = request.args.get('filter', 'all')
        
        # Apply filter if specified (Bonus feature)
        if filter_status in ['Pending', 'Completed']:
            tasks = [t for t in tasks if t['status'] == filter_status]
        
        return render_template('tasks.html', tasks=tasks, filter=filter_status)
        
    except Exception as e:
        flash(f'Error loading tasks: {str(e)}', 'error')
        return render_template('tasks.html', tasks=[], filter='all')


@app.route('/update', methods=['GET', 'POST'])
def update_task():
    """
    Update task route - handles task modification.
    GET: Display update form
    POST: Process updates to task description and status
    """
    if request.method == 'POST':
        try:
            task_id = int(request.form.get('task_id', 0))
            tasks = load_tasks()
            
            # Find task by ID
            task = next((t for t in tasks if t['task_id'] == task_id), None)
            
            if not task:
                flash(f'Task with ID {task_id} not found!', 'error')
                return redirect(url_for('update_task'))
            
            # Update fields if provided
            new_description = request.form.get('description', '').strip()
            mark_completed = request.form.get('mark_completed') == 'on'
            
            if new_description:
                task['description'] = new_description
            
            if mark_completed:
                task['status'] = 'Completed'
            
            # Save changes
            if save_tasks(tasks):
                flash(f'Task #{task_id} updated successfully!', 'success')
                return redirect(url_for('view_tasks'))
            else:
                flash('Error saving changes.', 'error')
                
        except ValueError:
            flash('Invalid Task ID. Please enter a number.', 'error')
        except Exception as e:
            flash(f'Error updating task: {str(e)}', 'error')
    
    # For GET request, optionally load task if ID in query params
    task = None
    task_id_param = request.args.get('id')
    if task_id_param:
        try:
            tasks = load_tasks()
            task = next((t for t in tasks if t['task_id'] == int(task_id_param)), None)
        except:
            pass
    
    return render_template('update.html', task=task)


@app.route('/delete', methods=['GET', 'POST'])
def delete_task():
    """
    Delete task route - handles task deletion.
    GET: Display delete form
    POST: Process task deletion
    """
    if request.method == 'POST':
        try:
            task_id = int(request.form.get('task_id', 0))
            tasks = load_tasks()
            
            # Find and remove task
            task = next((t for t in tasks if t['task_id'] == task_id), None)
            
            if not task:
                flash(f'Task with ID {task_id} not found!', 'error')
                return redirect(url_for('delete_task'))
            
            tasks.remove(task)
            
            if save_tasks(tasks):
                flash(f'Task #{task_id} "{task["title"]}" deleted successfully!', 'success')
                return redirect(url_for('view_tasks'))
            else:
                flash('Error deleting task.', 'error')
                
        except ValueError:
            flash('Invalid Task ID. Please enter a number.', 'error')
        except Exception as e:
            flash(f'Error deleting task: {str(e)}', 'error')
    
    return render_template('delete.html')


if __name__ == '__main__':
    # Create tasks.json if it doesn't exist
    if not os.path.exists(TASKS_FILE):
        save_tasks([])
    
    # Run Flask development server
    app.run(debug=True, host='0.0.0.0', port=5000)