# 📝 My To-Do List CLI

### *A tiny Python project to organize your day, one task at a time. 🌱*

> A simple and cute **Command-Line To-Do List** built with Python 🐍
> Created as a beginner project to practice Python fundamentals like **lists, dictionaries, functions, loops, conditions, and user input**.

---

## ✨ Preview

```text
-------------------------------
|       📝 MY TO-DO LIST       |
--------------------------------
1. Add Task
2. View Tasks
3. Complete Task
4. Delete Task
5. Exit

Choose an option:
```

Simple. Clean. No complicated UI.

Just you, your terminal, and your tasks. 💻✨

---

## 🌸 Features

### ➕ Add Tasks

Create a new task and add it to your list.

```text
Enter task : Learn Python
Task Added to the list!
```

---

### 📋 View Tasks

See all your current tasks in the terminal.

```text
📋 Your Tasks:

1. Learn Python
2. Build a project
3. Practice Git
```

---

### ✅ Complete Tasks

Mark a task as completed when you're done.

```text
1. Learn Python
2. Build a project

Enter task number to complete: 1

🎉 Task completed!
```

---

### 🗑️ Delete Tasks

Remove tasks that you no longer need.

```text
Enter task number to delete: 2

🗑️ Deleted: Build a project
```

---

### 🚪 Exit

Finish your session with a friendly goodbye. 👋

```text
👋 Goodbye! See you later!
```

---

# 🧠 What I Learned

This project helped me practice some of the most important Python fundamentals.

| Concept           | Used For                 |
| ----------------- | ------------------------ |
| 📝 Variables      | Storing data             |
| 📦 Lists          | Storing multiple tasks   |
| 🗂️ Dictionaries  | Storing task information |
| 🔧 Functions      | Organizing the program   |
| 🔁 `while` loop   | Keeping the menu running |
| 🔀 `if/elif/else` | Handling user choices    |
| 🔢 `enumerate()`  | Numbering tasks          |
| ⌨️ `input()`      | Getting user input       |
| 🛡️ `try/except`  | Handling invalid input   |
| 🔤 Strings        | Displaying messages      |

---

# 🏗️ How It Works

Each task is stored as a dictionary:

```python
{
    "title": "Learn Python",
    "completed": False
}
```

All tasks are then stored inside a list:

```python
tasks = []
```

So the basic structure looks like:

```text
tasks
  │
  ├── 📝 Task 1
  │     ├── title
  │     └── completed
  │
  ├── 📝 Task 2
  │     ├── title
  │     └── completed
  │
  └── 📝 Task 3
        ├── title
        └── completed
```

---

# 📂 Project Structure

```text
pyToDoListCli/
│
├── 🐍 index.py
│
└── 📖 README.md
```

---

# 🚀 Getting Started

## 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/pyToDoListCli.git
```

## 2️⃣ Enter the project folder

```bash
cd pyToDoListCli
```

## 3️⃣ Run the program

```bash
python index.py
```

And you're ready! 🎉

---

# 🛠️ Built With

🐍 **Python**

No external libraries are required.

That's what makes this project perfect for beginners. 🌱

---

# 🔮 Future Improvements

This is just **Version 1.0**. 🚀

Some things I'd like to add in the future:

* [ ] 💾 Save tasks to a file
* [ ] 📂 Load tasks when the program starts
* [ ] 📅 Add due dates
* [ ] ⭐ Add task priorities
* [ ] 🔍 Search tasks
* [ ] 🏷️ Add task categories
* [ ] 🎨 Improve the CLI interface
* [ ] 📊 Show task statistics
* [ ] 💾 Store tasks using JSON
* [ ] 🖥️ Build a GUI version

---

# 🌱 My Learning Journey

This project is part of my journey into **Python development**.

I'm starting with small CLI applications and gradually working toward bigger projects involving:

```text
🐍 Python
   ↓
🧠 Problem Solving
   ↓
📁 File Handling
   ↓
🗄️ Databases
   ↓
🌐 Backend Development
   ↓
🤖 AI & Automation
   ↓
🚀 Real Projects
```

Every small project is one step forward. 💚

---

# 💡 Why I Built This

Because sometimes the best way to learn programming isn't by watching another tutorial...

It's by **building something yourself.** 👨‍💻✨

This To-Do List may be simple, but it helped me understand how different Python concepts work together to create an actual usable program.

---

<div align="center">

### 📝 Plan it.

### ✅ Do it.

### 🌱 Learn from it.

**Made with 🐍 Python & ❤️ curiosity**

⭐ If you like this beginner project, consider giving it a star!

</div>
