#!/usr/bin/env python3
"""
Demo script to showcase the TodoManager functionality
"""

from todo import TodoManager
import os

def demo_todo_functionality():
    """Demonstrate the todo application features."""
    print("🚀 Python To-Do CLI Demo")
    print("=" * 40)
    
    # Create a demo todo manager with a test file
    demo_file = "demo_tasks.json"
    todo = TodoManager(demo_file)
    
    # Clean start
    if os.path.exists(demo_file):
        os.remove(demo_file)
    todo = TodoManager(demo_file)
    
    print("\n1. Adding tasks...")
    tasks_to_add = [
        "Learn Python fundamentals",
        "Build a CLI application",
        "Write comprehensive documentation",
        "Create unit tests",
        "Deploy to GitHub"
    ]
    
    for task in tasks_to_add:
        todo.add_task(task)
        print(f"   ✓ Added: {task}")
    
    print("\n2. Viewing all tasks:")
    todo.view_tasks()
    
    print("\n3. Completing some tasks...")
    todo.complete_task(1)  # Learn Python fundamentals
    todo.complete_task(3)  # Write comprehensive documentation
    
    print("\n4. Viewing tasks after completion:")
    todo.view_tasks()
    
    print("\n5. Viewing only pending tasks:")
    todo.view_tasks(show_completed=False)
    
    print("\n6. Task statistics:")
    stats = todo.get_stats()
    print(f"   📊 Total: {stats['total']}")
    print(f"   ✅ Completed: {stats['completed']}")
    print(f"   ⏳ Pending: {stats['pending']}")
    print(f"   📈 Completion Rate: {(stats['completed']/stats['total']*100):.1f}%")
    
    print("\n7. Deleting a task...")
    todo.delete_task(2)  # Build a CLI application
    
    print("\n8. Final task list:")
    todo.view_tasks()
    
    print("\n9. Final statistics:")
    stats = todo.get_stats()
    print(f"   📊 Total: {stats['total']}")
    print(f"   ✅ Completed: {stats['completed']}")
    print(f"   ⏳ Pending: {stats['pending']}")
    
    # Clean up demo file
    if os.path.exists(demo_file):
        os.remove(demo_file)
    
    print("\n🎉 Demo completed successfully!")
    print("Run 'python todo.py' to start the interactive application.")

if __name__ == "__main__":
    demo_todo_functionality()