tasks = []

def show_tasks():
    if not tasks:
        print("\nNo tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        if task.strip() != "":
            tasks.append(task)
            print("✅ Task added!")
        else:
            print("⚠️ Task cannot be empty")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()
        if tasks:
            try:
                num = int(input("Enter task number to delete: "))
                if 0 < num <= len(tasks):
                    confirm = input("Are you sure? (y/n): ")
                    if confirm.lower() == "y":
                        removed = tasks.pop(num - 1)
                        print(f"🗑️ '{removed}' deleted!")
                else:
                    print("⚠️ Invalid task number")
            except ValueError:
                print("⚠️ Please enter a valid number")

    elif choice == "4":
        print("👋 Exiting... Goodbye!")
        break

    else:
        print("⚠️ Invalid choice, try again")