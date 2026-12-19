from datetime import datetime, timedelta
import json
import os

# JSON file path (same file used by gui.py)
file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.json")


def load_expenses():
    """Load expenses from the JSON file."""
    if not os.path.exists(file_path):
        return []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not read expenses: {error}")
        return []


def save_expenses(expenses):
    """Save expenses to the JSON file."""
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def get_name(expense):
    """Support both the new ('name') and old ('category') format."""
    return expense.get("name", expense.get("category", "Unknown"))


def get_date(expense):
    """Return the expense date, or None if it is missing or invalid."""
    try:
        return datetime.strptime(expense["date"], "%Y-%m-%d").date()
    except (ValueError, KeyError, TypeError):
        return None


def get_amount(expense):
    """Return the amount as a float, or 0 if it is missing or invalid."""
    try:
        return float(expense.get("amount", 0))
    except (ValueError, TypeError):
        return 0.0


def ask_date_range():
    """Ask for start and end date. Return (start, end) or None."""
    try:
        start = datetime.strptime(
            input("Enter start date (YYYY-MM-DD): "), "%Y-%m-%d"
        ).date()
        end = datetime.strptime(
            input("Enter end date (YYYY-MM-DD): "), "%Y-%m-%d"
        ).date()
    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD.")
        return None

    if start > end:
        print("Start date cannot be after end date!")
        return None

    return start, end


def filter_by_range(expenses, start, end):
    """Return expenses from start to end, including both dates."""
    result = []
    for expense in expenses:
        expense_date = get_date(expense)
        if expense_date is not None and start <= expense_date <= end:
            result.append(expense)
    return result


def print_report(title, items):
    """Print a list of expenses with total and count."""
    print(f"\n====== {title} ======")

    if not items:
        print("No expenses found.")
        return

    total = 0
    for number, expense in enumerate(items, start=1):
        amount = get_amount(expense)
        print(f"{number}. {get_name(expense)} - {amount} - {expense.get('date')}")
        total += amount

    print("-" * 34)
    print("Total Expenses:", total)
    print("Number of Expenses:", len(items))


expenses = load_expenses()

# Main Menu
while True:
    print("\n====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Last 7 Days Expenses")
    print("3. Date Range Report")
    print("4. Delete by Date Range")
    print("5. Exit")
    print("=============================")

    choice = input("Choose an option (1-5): ").strip()

    # Option 1: Add Expense
    if choice == "1":
        while True:
            expense_name = input("\nEnter expense name (or 'done' to return to menu): ").strip()

            if expense_name.lower() == "done":
                break

            if expense_name == "":
                print("Expense name cannot be empty!")
                continue

            try:
                expense_amount = float(input("Enter expense amount: "))
            except ValueError:
                print("Invalid amount! Please enter a number.")
                continue

            if expense_amount <= 0:
                print("Amount must be greater than zero!")
                continue

            expenses.append({
                "name": expense_name,
                "amount": expense_amount,
                "date": datetime.now().strftime("%Y-%m-%d")
            })

            try:
                save_expenses(expenses)
                print("Expense added successfully!")
            except OSError as error:
                print(f"Could not save expense: {error}")

    # Option 2: View Last 7 Days Expenses
    elif choice == "2":
        today = datetime.now().date()
        start_date = today - timedelta(days=6)
        items = filter_by_range(expenses, start_date, today)
        print_report("Last 7 Days Expenses", items)

    # Option 3: Date Range Report
    elif choice == "3":
        date_range = ask_date_range()
        if date_range is None:
            continue
        items = filter_by_range(expenses, date_range[0], date_range[1])
        print_report("Date Range Report", items)

    # Option 4: Delete by Date Range
    elif choice == "4":
        date_range = ask_date_range()
        if date_range is None:
            continue

        to_delete = filter_by_range(expenses, date_range[0], date_range[1])

        if not to_delete:
            print("No expenses found in this date range.")
            continue

        print_report("Expenses to Delete", to_delete)
        confirm = input("Are you sure you want to delete these expenses? (yes/no): ")

        if confirm.strip().lower() == "yes":
            expenses = [e for e in expenses if e not in to_delete]
            try:
                save_expenses(expenses)
                print("Expenses deleted successfully!")
            except OSError as error:
                print(f"Could not save changes: {error}")
        else:
            print("Delete cancelled.")

    # Option 5: Exit
    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid option! Please choose between 1 and 5.")