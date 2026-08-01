
my_tasks = [] 


def display_menu():
    """View: shows the menu options to the user."""
    print("\n========== TO-DO LIST ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")
    print("=================================")


def add_task():
    """Process: takes user input and appends it to the list."""
    task = input("Enter the task you want to add: ").strip()

    if task == "":
        print("Task cannot be empty. Please try again.")
    else:
        my_tasks.append(task)
        print(f'Task "{task}" added successfully!')


def view_tasks():
    """Display: reads and prints every item in the list."""
    if not my_tasks:
        print("No tasks yet. Add one to get started!")
    else:
        print("\nYour Tasks:")
        for index, task in enumerate(my_tasks, start=1):
            print(f"{index}. {task}")


def main():
    """Entry point: runs the main program loop."""
    while True:
        display_menu()
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            print("Exiting To-Do List. Goodbye!")
            print("(Note: RAM is volatile — tasks are lost once the program ends.)")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()