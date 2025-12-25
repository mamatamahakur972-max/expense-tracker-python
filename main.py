def add_expense(amount, category, note):
    with open("expenses.txt", "a") as file:
        file.write(f"{amount},{category},{note}\n")
    print("Expense added successfully!")


def view_expenses():
    try:
        with open("expenses.txt", "r") as file:
            print("\nAmount | Category | Note")
            print("-" * 30)
            for line in file:
                amount, category, note = line.strip().split(",")
                print(f"{amount} | {category} | {note}")
    except FileNotFoundError:
        print("No expenses found.")


def main():
    while True:
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            amount = input("Enter amount: ")
            category = input("Enter category: ")
            note = input("Enter note: ")
            add_expense(amount, category, note)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            print("Thank you for using Expense Tracker.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
