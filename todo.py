#!/usr/bin/env python3
"""
Python To-Do CLI Application
A simple command-line task management tool with persistent storage.
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class TodoManager:
    """Manages todo tasks with file persistence."""
    
    def __init__(self, data_file: str = "tasks.json"):
        self.data_file = data_file
        self.tasks = self.load_tasks()
    
    def load_tasks(self) -> List[Dict]:
        """Load tasks from JSON file."""
        if not os.path.exists(self.data_file):
            return []
        
        try:
            with open(self.data_file, 'r', encoding='utf-8') as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            print(f"Warning: Could not load {self.data_file}. Starting with empty task list.")
            return []
    
    def save_tasks(self) -> bool:
        """Save tasks to JSON file."""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as file:
                json.dump(self.tasks, file, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving tasks: {e}")
            return False
    
    def add_task(self, description: str) -> bool:
        """Add a new task."""
        if not description.strip():
            print("Error: Task description cannot be empty.")
            return False
        
        task = {
            "id": len(self.tasks) + 1,
            "description": description.strip(),
            "completed": False,
            "created_at": datetime.now().isoformat(),
            "completed_at": None
        }
        
        self.tasks.append(task)
        return self.save_tasks()
    
    def view_tasks(self, show_completed: bool = True) -> None:
        """Display all tasks."""
        if not self.tasks:
            print("No tasks found. Add some tasks to get started!")
            return
        
        print("\n" + "="*50)
        print("YOUR TASKS")
        print("="*50)
        
        for task in self.tasks:
            if not show_completed and task["completed"]:
                continue
            
            status = "✓" if task["completed"] else "○"
            description = task["description"]
            
            if task["completed"]:
                print(f"{status} [{task['id']}] {description} (Completed)")
            else:
                print(f"{status} [{task['id']}] {description}")
        
        print("="*50)
    
    def complete_task(self, task_id: int) -> bool:
        """Mark a task as completed."""
        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return False
        
        if task["completed"]:
            print(f"Task '{task['description']}' is already completed.")
            return False
        
        task["completed"] = True
        task["completed_at"] = datetime.now().isoformat()
        
        if self.save_tasks():
            print(f"✓ Task '{task['description']}' marked as completed!")
            return True
        return False
    
    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID."""
        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return False
        
        description = task["description"]
        self.tasks = [t for t in self.tasks if t["id"] != task_id]
        
        # Reassign IDs to maintain sequence
        for i, task in enumerate(self.tasks):
            task["id"] = i + 1
        
        if self.save_tasks():
            print(f"✗ Task '{description}' deleted successfully!")
            return True
        return False
    
    def find_task_by_id(self, task_id: int) -> Optional[Dict]:
        """Find a task by its ID."""
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None
    
    def get_stats(self) -> Dict[str, int]:
        """Get task statistics."""
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task["completed"])
        pending = total - completed
        
        return {
            "total": total,
            "completed": completed,
            "pending": pending
        }


def display_menu() -> None:
    """Display the main menu."""
    print("\n" + "="*30)
    print("   PYTHON TO-DO CLI")
    print("="*30)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. View Pending Tasks")
    print("4. Complete Task")
    print("5. Delete Task")
    print("6. Show Statistics")
    print("7. Exit")
    print("="*30)


def get_user_choice() -> str:
    """Get and validate user menu choice."""
    while True:
        choice = input("Enter your choice (1-7): ").strip()
        if choice in ['1', '2', '3', '4', '5', '6', '7']:
            return choice
        print("Invalid choice. Please enter a number between 1 and 7.")


def get_task_id() -> Optional[int]:
    """Get and validate task ID from user."""
    try:
        task_id = int(input("Enter task ID: ").strip())
        if task_id <= 0:
            print("Error: Task ID must be a positive number.")
            return None
        return task_id
    except ValueError:
        print("Error: Please enter a valid number.")
        return None


def main():
    """Main application loop."""
    print("Welcome to Python To-Do CLI!")
    print("Manage your tasks efficiently from the command line.")
    
    todo_manager = TodoManager()
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == '1':
            # Add Task
            description = input("Enter task description: ").strip()
            if todo_manager.add_task(description):
                print("✓ Task added successfully!")
            else:
                print("✗ Failed to add task.")
        
        elif choice == '2':
            # View All Tasks
            todo_manager.view_tasks(show_completed=True)
        
        elif choice == '3':
            # View Pending Tasks
            todo_manager.view_tasks(show_completed=False)
        
        elif choice == '4':
            # Complete Task
            todo_manager.view_tasks(show_completed=False)
            if todo_manager.tasks:
                task_id = get_task_id()
                if task_id:
                    todo_manager.complete_task(task_id)
        
        elif choice == '5':
            # Delete Task
            todo_manager.view_tasks()
            if todo_manager.tasks:
                task_id = get_task_id()
                if task_id:
                    confirm = input(f"Are you sure you want to delete task {task_id}? (y/N): ")
                    if confirm.lower() == 'y':
                        todo_manager.delete_task(task_id)
                    else:
                        print("Delete operation cancelled.")
        
        elif choice == '6':
            # Show Statistics
            stats = todo_manager.get_stats()
            print(f"\n📊 Task Statistics:")
            print(f"Total Tasks: {stats['total']}")
            print(f"Completed: {stats['completed']}")
            print(f"Pending: {stats['pending']}")
            
            if stats['total'] > 0:
                completion_rate = (stats['completed'] / stats['total']) * 100
                print(f"Completion Rate: {completion_rate:.1f}%")
        
        elif choice == '7':
            # Exit
            print("Thank you for using Python To-Do CLI!")
            print("Stay productive! 🚀")
            break


if __name__ == "__main__":
    main()