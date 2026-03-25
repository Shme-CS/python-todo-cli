# Python To-Do CLI 📝

A simple yet powerful command-line To-Do application built with Python that helps you manage tasks efficiently with persistent storage.

## 🌟 Features

- ✅ **Add Tasks**: Create new tasks with descriptions
- 👀 **View Tasks**: Display all tasks or filter by status
- ✔️ **Complete Tasks**: Mark tasks as completed with timestamps
- 🗑️ **Delete Tasks**: Remove tasks with confirmation
- 📊 **Statistics**: View completion rates and task counts
- 💾 **Persistent Storage**: Tasks saved to JSON file automatically
- 🛡️ **Error Handling**: Robust input validation and error management
- 🎨 **Clean Interface**: User-friendly menu-driven system

## 🎯 Learning Outcomes

This project demonstrates proficiency in:

- **Data Structures**: Lists and dictionaries for task management
- **File I/O**: JSON file handling for data persistence
- **Object-Oriented Programming**: Clean class-based architecture
- **Error Handling**: Comprehensive exception management
- **User Interface**: Interactive menu systems and input validation
- **Code Organization**: Modular functions and clean code practices
- **Documentation**: Type hints and comprehensive docstrings

## 🛠️ Technologies Used

- **Python 3.7+** (Standard Library Only)
- **JSON** for data storage
- **datetime** for timestamps
- **typing** for type hints

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Shme-CS/python-todo-cli.git
   cd python-todo-cli
   ```

2. **Ensure Python 3.7+ is installed:**
   ```bash
   python --version
   ```

3. **No additional dependencies required!** Uses Python standard library only.

## 🚀 How to Run

```bash
python todo.py
```

Or make it executable (Unix/Linux/macOS):
```bash
chmod +x todo.py
./todo.py
```

## 💡 Example Usage

### Adding Tasks
```
Enter your choice (1-7): 1
Enter task description: Complete Python project
✓ Task added successfully!
```

### Viewing Tasks
```
==================================================
YOUR TASKS
==================================================
○ [1] Complete Python project
○ [2] Write documentation
✓ [3] Review code (Completed)
==================================================
```

### Completing Tasks
```
Enter your choice (1-7): 4
Enter task ID: 1
✓ Task 'Complete Python project' marked as completed!
```

## 📋 Sample Output

```
Welcome to Python To-Do CLI!
Manage your tasks efficiently from the command line.

==============================
   PYTHON TO-DO CLI
==============================
1. Add Task
2. View All Tasks
3. View Pending Tasks
4. Complete Task
5. Delete Task
6. Show Statistics
7. Exit
==============================
Enter your choice (1-7): 6

📊 Task Statistics:
Total Tasks: 5
Completed: 3
Pending: 2
Completion Rate: 60.0%
```

## 📁 Project Structure

```
python-todo-cli/
├── todo.py           # Main application file
├── demo.py           # Demonstration script
├── tasks.json        # Data storage (auto-created)
├── README.md         # Project documentation
├── LICENSE           # MIT License
└── .gitignore        # Git ignore rules
```

## 🏗️ Code Architecture

### Classes
- **`TodoManager`**: Core class handling all task operations and file I/O

### Key Methods
- `add_task()`: Creates new tasks with validation
- `view_tasks()`: Displays tasks with filtering options
- `complete_task()`: Marks tasks as completed
- `delete_task()`: Removes tasks with ID reassignment
- `load_tasks()` / `save_tasks()`: File persistence operations

### Data Structure
```python
{
    "id": 1,
    "description": "Task description",
    "completed": false,
    "created_at": "2024-01-15T10:30:00",
    "completed_at": null
}
```

## 🔮 Future Improvements

### Phase 1: Enhanced CLI
- [ ] Task priorities (High, Medium, Low)
- [ ] Due dates and reminders
- [ ] Task categories/tags
- [ ] Search and filter functionality
- [ ] Task editing capabilities

### Phase 2: Advanced Features
- [ ] Multiple task lists/projects
- [ ] Task dependencies
- [ ] Recurring tasks
- [ ] Export to different formats (CSV, PDF)
- [ ] Backup and restore functionality

### Phase 3: Modern Interfaces
- [ ] **GUI Version**: Tkinter or PyQt desktop application
- [ ] **Web Interface**: Flask/Django web application
- [ ] **REST API**: FastAPI backend for mobile apps
- [ ] **Database Integration**: SQLite or PostgreSQL
- [ ] **Cloud Sync**: Google Drive or Dropbox integration

### Phase 4: Enterprise Features
- [ ] Multi-user support
- [ ] Team collaboration
- [ ] Real-time synchronization
- [ ] Analytics and reporting
- [ ] Integration with calendar apps

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit changes**: `git commit -m 'Add amazing feature'`
4. **Push to branch**: `git push origin feature/amazing-feature`
5. **Open a Pull Request**

### Development Guidelines
- Follow PEP 8 style guidelines
- Add type hints for new functions
- Include docstrings for all methods
- Write tests for new features
- Update documentation as needed

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Shmelis Solomon**
- GitHub: [@Shme-CS](https://github.com/Shme-CS)
- LinkedIn: [LinkedIn](https://linkedin.com/in/yourprofile)
- Email: shme.solo@gmail.com

---

⭐ **Star this repository if you found it helpful!**

*Built with ❤️ and Python*