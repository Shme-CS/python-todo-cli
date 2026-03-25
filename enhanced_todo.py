#!/usr/bin/env python3
"""
Enhanced Python To-Do CLI Application
Extended version with better completed/pending task management
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class EnhancedTodoManager:
    """Enhanced todo manager with better completed/pending handling."""
    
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
    
    def add_task(self, description: str, priority: str = "medium") -> bool:
        """Add a new task with priority."""
        if not description.strip():
            print("Error: Task description cannot be empty.")
            return False
        
        task = {
            "id": len(self.tasks) + 1,
            "description": description.strip(),
            "priority": priority.lower(),
            "completed": False,
            "created_at": datetime.now().isoformat(),
            "completed_at": None
        }
        
        self.tasks.append(task)
        return self.save_tasks()
    
    def view_tasks(self, filter_type: str = "all") -> None:
        """Display tasks with filtering options."""
        if not self.tasks:
            print("No tasks found. Add some tasks to get started!")
            return
        
        # Filter tasks based on type
        filtered_tasks = []
        if filter_type == "pending":
            filtered_tasks = [t for t in self.tasks if not t["completed"]]
        elif filter_type == "completed":
            filtered_tasks = [t for t in self.tasks if t["completed"]]
        else:  # all
            filtered_tasks = self.tasks
        
        if not filtered_tasks:
            print(f"No {filter_type} tasks found.")
            return
        
        print(f"\n{'='*60}")
        print(f"YOUR {filter_type.upper()} TASKS")
        print(f"{'='*60}")
        
        for task in filtered_tasks:
            status = "✅" if task["completed"] else "⏳"
            priority = task.get("priority", "medium")
            priority_icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(priority, "🟡")
            
            description = task["description"]
            
            if task["completed"]:
                completed_date = task.get("completed_at", "")
                if completed_date:
                    date_str = datetime.fromisoformat(completed_date).strftime("%Y-%m-%d")
                    print(f"{status} [{task['id']}] {description} (Completed on {date_str})")
                else:
                    print(f"{status} [{task['id']}] {description} (Completed)")
            else:
                print(f"{status} [{task['id']}] {priority_icon} {description}")
        
        print(f"{'='*60}")
    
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
            print(f"✅ Task '{task['description']}' marked as completed!")
            return True
        return False
    
    def uncomplete_task(self, task_id: int) -> bool:
        """Mark a completed task as pending again."""
        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return False
        
        if not task["completed"]:
            print(f"Task '{task['description']}' is already pending.")
            return False
        
        task["completed"] = False
        task["completed_at"] = None
        
        if self.save_tasks():
            print(f"⏳ Task '{task['description']}' marked as pending!")
            return True
        return False
    
    def delete_completed_tasks(self) -> bool:
        """Delete all completed tasks."""
        completed_tasks = [t for t in self.tasks if t["completed"]]
        if not completed_tasks:
            print("No completed tasks to delete.")
            return False
        
        count = len(completed_tasks)
        self.tasks = [t for t in self.tasks if not t["completed"]]
        
        # Reassign IDs
        for i, task in enumerate(self.tasks):
            task["id"] = i + 1
        
        if self.save_tasks():
            print(f"✅ Deleted {count} completed task(s)!")
            return True
        return False
    
    def find_task_by_id(self, task_id: int) -> Optional[Dict]:
        """Find a task by its ID."""
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None
    
    def get_detailed_stats(self) -> Dict:
        """Get detailed task statistics."""
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task["completed"])
        pending = total - completed
        
        # Priority breakdown for pending tasks
        pending_tasks = [t for t in self.tasks if not t["completed"]]
        high_priority = sum(1 for t in pending_tasks if t.get("priority") == "high")
        medium_priority = sum(1 for t in pending_tasks if t.get("priority") == "medium")
        low_priority = sum(1 for t in pending_tasks if t.get("priority") == "low")
        
        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "high_priority": high_priority,
            "medium_priority": medium_priority,
            "low_priority": low_priority
        }


def display_enhanced_menu() -> None:
    """Display the enhanced menu."""
    print("\n" + "="*40)
    print("   ENHANCED PYTHON TO-DO CLI")
    print("="*40)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. View Pending Tasks")
    print("4. View Completed Tasks")
    print("5. Complete Task")
    print("6. Mark Task as Pending")
    print("7. Delete Task")
    print("8. Delete All Completed Tasks")
    print("9. Show Statistics")
    print("10. Exit")
    print("="*40)


def get_enhanced_choice() -> str:
    """Get and validate user menu choice."""
    while True:
        choice = input("Enter your choice (1-10): ").strip()
        if choice in [str(i) for i in range(1, 11)]:
            return choice
        print("Invalid choice. Please enter a number between 1 and 10.")


def get_priority() -> str:
    """Get task priority from user."""
    while True:
        priority = input("Enter priority (high/medium/low) [default: medium]: ").strip().lower()
        if not priority:
            return "medium"
        if priority in ["high", "medium", "low"]:
            return priority
        print("Invalid priority. Please enter 'high', 'medium', or 'low'.")


def main_enhanced():
    """Enhanced main application loop."""
    print("Welcome to Enhanced Python To-Do CLI!")
    print("Manage your tasks with priorities and better organization.")
    
    todo_manager = EnhancedTodoManager()
    
    while True:
        display_enhanced_menu()
        choice = get_enhanced_choice()
        
        if choice == '1':
            # Add Task
            description = input("Enter task description: ").strip()
            priority = get_priority()
            if todo_manager.add_task(description, priority):
                print(f"✅ Task added successfully with {priority} priority!")
            else:
                print("❌ Failed to add task.")
        
        elif choice == '2':
            # View All Tasks
            todo_manager.view_tasks("all")
        
        elif choice == '3':
            # View Pending Tasks
            todo_manager.view_tasks("pending")
        
        elif choice == '4':
            # View Completed Tasks
            todo_manager.view_tasks("completed")
        
        elif choice == '5':
            # Complete Task
            todo_manager.view_tasks("pending")
            if any(not t["completed"] for t in todo_manager.tasks):
                try:
                    task_id = int(input("Enter task ID to complete: ").strip())
                    todo_manager.complete_task(task_id)
                except ValueError:
                    print("❌ Please enter a valid number.")
        
        elif choice == '6':
            # Mark Task as Pending
            todo_manager.view_tasks("completed")
            if any(t["completed"] for t in todo_manager.tasks):
                try:
                    task_id = int(input("Enter task ID to mark as pending: ").strip())
                    todo_manager.uncomplete_task(task_id)
                except ValueError:
                    print("❌ Please enter a valid number.")
        
        elif choice == '7':
            # Delete Task
            todo_manager.view_tasks("all")
            if todo_manager.tasks:
                try:
                    task_id = int(input("Enter task ID to delete: ").strip())
                    confirm = input(f"Are you sure you want to delete task {task_id}? (y/N): ")
                    if confirm.lower() == 'y':
                        task = todo_manager.find_task_by_id(task_id)
                        if task:
                            todo_manager.tasks = [t for t in todo_manager.tasks if t["id"] != task_id]
                            # Reassign IDs
                            for i, t in enumerate(todo_manager.tasks):
                                t["id"] = i + 1
                            todo_manager.save_tasks()
                            print(f"✅ Task deleted successfully!")
                    else:
                        print("Delete operation cancelled.")
                except ValueError:
                    print("❌ Please enter a valid number.")
        
        elif choice == '8':
            # Delete All Completed Tasks
            completed_count = sum(1 for t in todo_manager.tasks if t["completed"])
            if completed_count > 0:
                confirm = input(f"Delete all {completed_count} completed tasks? (y/N): ")
                if confirm.lower() == 'y':
                    todo_manager.delete_completed_tasks()
                else:
                    print("Operation cancelled.")
            else:
                print("No completed tasks to delete.")
        
        elif choice == '9':
            # Show Statistics
            stats = todo_manager.get_detailed_stats()
            print(f"\n📊 Detailed Task Statistics:")
            print(f"{'='*30}")
            print(f"📋 Total Tasks: {stats['total']}")
            print(f"✅ Completed: {stats['completed']}")
            print(f"⏳ Pending: {stats['pending']}")
            print(f"\n🎯 Pending by Priority:")
            print(f"🔴 High: {stats['high_priority']}")
            print(f"🟡 Medium: {stats['medium_priority']}")
            print(f"🟢 Low: {stats['low_priority']}")
            
            if stats['total'] > 0:
                completion_rate = (stats['completed'] / stats['total']) * 100
                print(f"\n📈 Completion Rate: {completion_rate:.1f}%")
        
        elif choice == '10':
            # Exit
            print("Thank you for using Enhanced Python To-Do CLI!")
            print("Stay productive! 🚀")
            break


if __name__ == "__main__":
    main_enhanced()