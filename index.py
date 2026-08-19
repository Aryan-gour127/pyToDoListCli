tasks = []

def showMenu():
    print("\n-------------------------------")
    print("|       📝 MY TO-DO LIST        |")
    print("--------------------------------")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

def AddTask():
    task = input("Enter task : ")
    tasks.append({"title" : task , "complete" : False})
    print("Task Added to the list!")

def ViewTask():
    if not tasks:
        print("📭 No tasks yet!")
        return

    print("\n📋 Your Tasks:")

    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

def CompleteTask():
    ViewTask()

    if not tasks:
        return
    try:
        number = int(input("\nEnter task number to complete: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("🎉 Task completed!")
        else:
            print("❌ Invalid task number.")

    except ValueError:
        print("❌ Please enter a number.")

def DeleteTask():
    ViewTask()

    if not tasks:
        return

    try:
        number = int(input("\nEnter task number to delete: "))

        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            print(f"🗑️ Deleted: {removed['title']}")
        else:
            print("❌ Invalid task number.")

    except ValueError:
        print("❌ Please enter a number.")

while True:
    showMenu()

    choice = input("\nChoose an option: ")

    if choice == "1":
        AddTask()

    elif choice == "2":
        ViewTask()

    elif choice == "3":
        CompleteTask()

    elif choice == "4":
        DeleteTask()

    elif choice == "5":
        print("\n👋 Goodbye! See you later!")
        break

    else:
        print("❌ Invalid option. Please choose 1-5.")