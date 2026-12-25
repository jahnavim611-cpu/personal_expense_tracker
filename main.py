import csv
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


def create_file():
    """Create the CSV file with a header if it does not exist."""
    try:
        with open(FILE, "r", newline="", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_expenses():
    """Read all expenses from the CSV file."""
    try:
        with open(FILE, "r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        create_file()
        return []


def save_expense(expense):
    """Add one expense row to the CSV file."""
    create_file()
    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)


def get_valid_date():
    while True:
        date_text = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return date_text
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD (example: 2026-12-25).")


def get_valid_amount():
    while True:
        amount_text = input("Enter amount (INR): ").strip()
        try:
            amount = float(amount_text)
            if amount < 0:
                print("Amount cannot be negative.")
                continue
            return f"{amount:.2f}"
        except ValueError:
            print("Please enter a valid number.")


def add_expense():
    print("\n--- Add Expense ---")
    date = get_valid_date()
    category = input("Enter category (Food/Travel/Study/Bills/Fun): ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Enter category: ").strip()

    description = input("Enter description: ").strip()
    while not description:
        print("Description cannot be empty.")
        description = input("Enter description: ").strip()

    amount = get_valid_amount()

    expense = {
        "date": date,
        "category": category.title(),
        "description": description,
        "amount": amount
    }
    save_expense(expense)
    print("Expense saved successfully!")


def display_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n{:<12} {:<14} {:<25} {:>12}".format(
        "Date", "Category", "Description", "Amount (INR)"
    ))
    print("-" * 67)

    for expense in expenses:
        print("{:<12} {:<14} {:<25} {:>12}".format(
            expense["date"],
            expense["category"][:14],
            expense["description"][:25],
            f'{float(expense["amount"]):.2f}'
        ))


def view_all_expenses():
    print("\n--- All Expenses ---")
    display_expenses(load_expenses())


def filter_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses available to filter.")
        return

    print("\n1. Filter by category")
    print("2. Filter by month")
    choice = input("Choose a filter (1-2): ").strip()

    if choice == "1":
        category = input("Enter category: ").strip().lower()
        filtered = [
            expense for expense in expenses
            if expense["category"].lower() == category
        ]
    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()
        try:
            datetime.strptime(month, "%Y-%m")
            filtered = [
                expense for expense in expenses
                if expense["date"][:7] == month
            ]
        except ValueError:
            print("Invalid month. Please use YYYY-MM.")
            return
    else:
        print("Invalid choice.")
        return

    display_expenses(filtered)


def show_summary():
    expenses = load_expenses()
    if not expenses:
        print("No expenses available for summary.")
        return

    category_totals = defaultdict(float)
    grand_total = 0.0
    biggest_expense = None

    for expense in expenses:
        amount = float(expense["amount"])
        category_totals[expense["category"]] += amount
        grand_total += amount

        if biggest_expense is None or amount > float(biggest_expense["amount"]):
            biggest_expense = expense

    print("\n--- Expense Summary ---")
    print("Total spending by category:")
    for category, total in sorted(category_totals.items()):
        print(f"{category}: INR {total:.2f}")

    print(f"\nGrand Total: INR {grand_total:.2f}")
    print(
        "Biggest Expense: "
        f'{biggest_expense["description"]} '
        f'({biggest_expense["category"]}) - '
        f'INR {float(biggest_expense["amount"]):.2f}'
    )


def main():
    create_file()

    while True:
        print("\n========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            print("Thank you for using Personal Expense Tracker!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()
