#!/usr/bin/env python3
"""
Demo for Enhanced To-Do CLI showing completed/pending management
"""

from enhanced_todo import EnhancedTodoManager
import os

def demo_enhanced_features():
    """Demonstrate enhanced completed/pending task management."""
    print("🚀 Enhanced Python To-Do CLI Demo")
    print("=" * 50)
    
    # Create demo manager
    demo_file = "enhanced_demo_tasks.json"
    if os.path.exists(demo_file):
        os.remove(demo_file)
    
    todo = EnhancedTodoManager(demo_file)
    
    print("\n1. Adding tasks with priorities...")
    tasks = [
        ("Fix critical bug", "high"),
        ("Write documentation", "medium"),
        ("Update README", "low"),
        ("Code review", "high"),
        ("Team meeting", "medium")
    ]
    
    for desc, priority in tasks:
        todo.add_task(desc, priority)
        print(f"   ✅ Added: {desc} ({priority} priority)")
    
    print("\n2. Viewing all tasks:")
    todo.view_tasks("all")
    
    print("\n3. Viewing only pending tasks:")
    todo.view_tasks("pending")
    
    print("\n4. Completing some tasks...")
    todo.complete_task(1)  # Fix critical bug
    todo.complete_task(3)  # Update README
    todo.complete_task(5)  # Team meeting
    
    print("\n5. Viewing completed tasks:")
    todo.view_tasks("completed")
    
    print("\n6. Viewing remaining pending tasks:")
    todo.view_tasks("pending")
    
    print("\n7. Detailed statistics:")
    stats = todo.get_detailed_stats()
    print(f"   📊 Total: {stats['total']}")
    print(f"   ✅ Completed: {stats['completed']}")
    print(f"   ⏳ Pending: {stats['pending']}")
    print(f"   🔴 High Priority Pending: {stats['high_priority']}")
    print(f"   🟡 Medium Priority Pending: {stats['medium_priority']}")
    print(f"   🟢 Low Priority Pending: {stats['low_priority']}")
    
    print("\n8. Marking a completed task as pending again...")
    todo.uncomplete_task(1)  # Mark "Fix critical bug" as pending
    
    print("\n9. Updated pending tasks:")
    todo.view_tasks("pending")
    
    print("\n10. Deleting all completed tasks...")
    todo.delete_completed_tasks()
    
    print("\n11. Final task list:")
    todo.view_tasks("all")
    
    # Cleanup
    if os.path.exists(demo_file):
        os.remove(demo_file)
    
    print("\n🎉 Enhanced demo completed!")
    print("Key features demonstrated:")
    print("✅ Task priorities (high/medium/low)")
    print("✅ Separate views for completed/pending tasks")
    print("✅ Mark completed tasks as pending again")
    print("✅ Bulk delete completed tasks")
    print("✅ Detailed statistics with priority breakdown")

if __name__ == "__main__":
    demo_enhanced_features()