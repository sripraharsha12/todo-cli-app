tasks = []

def add_task():
    task = input("Enter task: ").strip()
    tasks.append(task)
    print("Task added!")

def view_tasks():
    print("First task:", tasks[0])  # BUG: Crashes with IndexError if tasks list is empty
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t}")

def show_menu():
    print("\n1. Add Task | 2. View Tasks | 3. Delete Task | 4. Exit")

while True:
    show_menu()
    choice = input("Choose: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "4":
        break
