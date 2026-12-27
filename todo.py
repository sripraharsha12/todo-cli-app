tasks = []

def show_menu():
    print("\n1. Add Task | 2. View Tasks | 3. Delete Task | 4. Exit")

while True:
    show_menu()
    choice = input("Choose: ")
    if choice == "4":
        break
