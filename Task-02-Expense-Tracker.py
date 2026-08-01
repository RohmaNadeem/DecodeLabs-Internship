expenses = []

def add_expense():
    try:
        amount = float(input("Enter the expense amount: ").strip())
        if amount <= 0:
            print("Expense must be a positive number. Please try again.")
        else:
            expenses.append(amount)
            print(f'Expense of Rs.{amount:.2f} added successfully!')
    except ValueError:
        print("Invalid input. Please enter a numeric value.")

def view_expenses():
    if not expenses:
        print("No expenses recorded yet. Add one to get started!")
    else:
        print("\nYour Expenses:")
        for index, amount in enumerate(expenses, start=1):
            print(f"{index}. Rs.{amount:.2f}")

def show_total_spent():
    total = sum(expenses)
    print(f"\nTotal amount spent: Rs.{total:.2f}")

def display_menu():
    print("\n==========  Welcome to Expense Tracker ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Spent")
    print("4. Exit")
    print("=================================================")



def main():
    while True:
        display_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total_spent()
        elif choice == "4":
            print("Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
