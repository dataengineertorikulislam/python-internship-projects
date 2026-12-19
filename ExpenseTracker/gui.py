import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
# Expense Tracker GUI
import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os
from datetime import date, timedelta


# Get the path of the shared expense data file
DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "expenses.json"
)


# Load expenses from the JSON file
def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            expenses = json.load(file)

        if not isinstance(expenses, list):
            messagebox.showerror(
                "File Error",
                "The expense file must contain a JSON list.",
                parent=root
            )
            return []

        return expenses

    except (json.JSONDecodeError, OSError) as error:
        messagebox.showerror(
            "File Error",
            f"Could not read expenses:\n{error}",
            parent=root
        )
        return []


# Save expenses to the JSON file
def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


# Add a new expense
def add_expense():
    expense_date = simpledialog.askstring(
        "Add Expense",
        "Enter date (YYYY-MM-DD):",
        initialvalue=date.today().isoformat(),
        parent=root
    )

    if expense_date is None:
        return

    # Validate the date
    try:
        expense_date = date.fromisoformat(expense_date).isoformat()
    except ValueError:
        messagebox.showerror(
            "Invalid Date",
            "Please use YYYY-MM-DD format.",
            parent=root
        )
        return

    # Get the expense name
    name = simpledialog.askstring(
        "Add Expense",
        "Enter expense name:",
        parent=root
    )

    if name is None or not name.strip():
        return

    # Get the expense amount
    amount = simpledialog.askfloat(
        "Add Expense",
        "Enter expense amount:",
        minvalue=0.01,
        parent=root
    )

    if amount is None:
        return

    # Load existing records
    expenses = load_expenses()

    # Create a record matching main.py
    new_expense = {
        "name": name.strip(),
        "amount": amount,
        "date": expense_date
    }

    expenses.append(new_expense)

    # Save the new record
    try:
        save_expenses(expenses)
    except OSError as error:
        messagebox.showerror(
            "Save Error",
            f"Could not save expense:\n{error}",
            parent=root
        )
        return

    messagebox.showinfo(
        "Success",
        "Expense added successfully!",
        parent=root
    )


# Get the expense name from either the new or old data format
def get_expense_name(expense):
    return expense.get(
        "name",
        expense.get("category", "Unknown")
    )


# Display expenses in a separate window
def show_expenses(expenses, window_title):
    if not expenses:
        messagebox.showinfo(
            window_title,
            "No expenses found.",
            parent=root
        )
        return

    # Create the report window
    report_window = tk.Toplevel(root)
    report_window.title(window_title)
    report_window.geometry("700x450")
    report_window.configure(bg="#f4f6f9")

    # Create the heading
    heading = tk.Label(
        report_window,
        text=window_title,
        font=("Arial", 16, "bold"),
        bg="#f4f6f9",
        fg="#202938"
    )
    heading.pack(pady=10)

    # Create a text area and scrollbar
    text_frame = tk.Frame(report_window)
    text_frame.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    scrollbar = tk.Scrollbar(text_frame)
    scrollbar.pack(side="right", fill="y")

    text_box = tk.Text(
        text_frame,
        font=("Consolas", 11),
        yscrollcommand=scrollbar.set,
        wrap="none"
    )
    text_box.pack(side="left", fill="both", expand=True)

    scrollbar.config(command=text_box.yview)

    # Display each expense and calculate the total
    total = 0

    for expense in expenses:
        try:
            amount = float(expense.get("amount", 0))
        except (ValueError, TypeError):
            amount = 0

        expense_name = get_expense_name(expense)
        expense_date = expense.get("date", "Unknown")

        text_box.insert(
            "end",
            f"Date: {expense_date} | "
            f"Name: {expense_name} | "
            f"Amount: Tk {amount:.2f}\n"
        )

        total += amount

    # Display the total expense
    text_box.insert(
        "end",
        f"\nTotal Expense: Tk {total:.2f}"
    )

    # Make the report read-only
    text_box.config(state="disabled")


# Show expenses from the last seven days, including today
def view_last_7_days():
    expenses = load_expenses()

    today = date.today()
    first_day = today - timedelta(days=6)

    filtered_expenses = []

    for expense in expenses:
        try:
            expense_date = date.fromisoformat(expense["date"])

            if first_day <= expense_date <= today:
                filtered_expenses.append(expense)

        except (ValueError, KeyError, TypeError):
            # Skip records with invalid dates
            continue

    show_expenses(
        filtered_expenses,
        "Last 7 Days Expenses"
    )


# Show a bar chart of daily expenses for the last 7 days
def show_daily_expenses_chart():
    expenses = load_expenses()

    today = date.today()
    first_day = today - timedelta(days=6)

    # Create all 7 dates, including days with zero expenses
    daily_totals = {}
    for i in range(7):
        day = first_day + timedelta(days=i)
        daily_totals[day] = 0.0

    # Calculate total expense for each day
    for expense in expenses:
        try:
            expense_date = date.fromisoformat(expense["date"])
            amount = float(expense["amount"])

            if first_day <= expense_date <= today:
                daily_totals[expense_date] += amount

        except (ValueError, KeyError, TypeError):
            continue

    # Create a separate chart window
    chart_window = tk.Toplevel(root)
    chart_window.title("Daily Expenses Chart")
    chart_window.geometry("850x500")
    chart_window.configure(bg="#f4f6f9")

    # Prepare chart data
    dates = list(daily_totals.keys())
    amounts = list(daily_totals.values())
    labels = [day.strftime("%d %b") for day in dates]

    # Draw the bar chart
    figure = Figure(figsize=(8, 4.5), dpi=100)
    ax = figure.add_subplot(111)

    ax.bar(labels, amounts)
    ax.set_title("Daily Expenses - Last 7 Days")
    ax.set_xlabel("Date")
    ax.set_ylabel("Expense Amount (Tk)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    figure.tight_layout()

    # Display the chart inside the Tkinter window
    canvas = FigureCanvasTkAgg(
        figure,
        master=chart_window
    )
    canvas.draw()
    canvas.get_tk_widget().pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

# Show expenses between two dates
def date_range_report():
    start_date = simpledialog.askstring(
        "Date Range Report",
        "Enter start date (YYYY-MM-DD):",
        parent=root
    )

    if start_date is None:
        return

    end_date = simpledialog.askstring(
        "Date Range Report",
        "Enter end date (YYYY-MM-DD):",
        parent=root
    )

    if end_date is None:
        return

    # Validate the date range
    try:
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)

        if start > end:
            raise ValueError(
                "Start date must not be after end date."
            )

    except ValueError as error:
        messagebox.showerror(
            "Invalid Date",
            f"Please check the dates:\n{error}",
            parent=root
        )
        return

    expenses = load_expenses()
    filtered_expenses = []

    for expense in expenses:
        try:
            expense_date = date.fromisoformat(expense["date"])

            if start <= expense_date <= end:
                filtered_expenses.append(expense)

        except (ValueError, KeyError, TypeError):
            continue

    show_expenses(
        filtered_expenses,
        "Date Range Report"
    )

# Delete expenses between two dates
def delete_by_date_range():
    start_date = simpledialog.askstring(
        "Delete Expenses",
        "Enter start date (YYYY-MM-DD):",
        parent=root
    )

    if start_date is None:
        return

    end_date = simpledialog.askstring(
        "Delete Expenses",
        "Enter end date (YYYY-MM-DD):",
        parent=root
    )

    if end_date is None:
        return

    # Validate the date range
    try:
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)

        if start > end:
            raise ValueError(
                "Start date must not be after end date."
            )

    except ValueError as error:
        messagebox.showerror(
            "Invalid Date",
            f"Please check the dates:\n{error}",
            parent=root
        )
        return

    expenses = load_expenses()
    remaining_expenses = []
    deleted_count = 0

    # Keep records outside the selected date range
    for expense in expenses:
        try:
            expense_date = date.fromisoformat(expense["date"])

            if start <= expense_date <= end:
                deleted_count += 1
            else:
                remaining_expenses.append(expense)

        except (ValueError, KeyError, TypeError):
            # Preserve records with invalid dates
            remaining_expenses.append(expense)

    if deleted_count == 0:
        messagebox.showinfo(
            "Delete Expenses",
            "No expenses found in this date range.",
            parent=root
        )
        return

    # Confirm before deleting records
    confirm = messagebox.askyesno(
        "Confirm Delete",
        f"Delete {deleted_count} expense record(s)?",
        parent=root
    )

    if not confirm:
        return

    # Save the remaining records
    try:
        save_expenses(remaining_expenses)
    except OSError as error:
        messagebox.showerror(
            "Save Error",
            f"Could not update the expense file:\n{error}",
            parent=root
        )
        return

    messagebox.showinfo(
        "Success",
        f"Deleted {deleted_count} expense record(s).",
        parent=root
    )


# Close the application
def exit_app():
    confirm = messagebox.askyesno(
        "Exit",
        "Do you want to exit Expense Tracker?",
        parent=root
    )

    if confirm:
        root.destroy()

# Create the dashboard heading# Create the main application window
root = tk.Tk()
root.title("Expense Tracker Dashboard")
root.geometry("900x600")
root.configure(bg="#f4f6f9")

# Create the dashboard heading
title = tk.Label(
    root,
    text="Expense Tracker Dashboard",
    font=("Arial", 22, "bold"),
    bg="#f4f6f9",
    fg="#202938"
)
title.pack(pady=25)

# Create the Add Expense button
add_button = tk.Button(
    root,
    text="1. Add Expense",
    font=("Arial", 12),
    width=30,
    command=add_expense
)
add_button.pack(pady=8)


# Create the Last 7 Days button
last_7_days_button = tk.Button(
    root,
    text="2. View Last 7 Days Expenses",
    font=("Arial", 12),
    width=30,
    command=view_last_7_days
)
last_7_days_button.pack(pady=8)


# Create the Date Range Report button
report_button = tk.Button(
    root,
    text="3. Date Range Report",
    font=("Arial", 12),
    width=30,
    command=date_range_report
)
report_button.pack(pady=8)

# Create the Daily Expenses Chart button
chart_button = tk.Button(
    root,
    text="4. Daily Expenses Chart",
    font=("Arial", 12),
    width=30,
    command=show_daily_expenses_chart
)
chart_button.pack(pady=8)

# Create the Delete by Date Range button
delete_button = tk.Button(
    root,
    text="5. Delete by Date Range",
    font=("Arial", 12),
    width=30,
    command=delete_by_date_range
)
delete_button.pack(pady=8)

# Create the Exit button
exit_button = tk.Button(
    root,
    text="6. Exit",
    font=("Arial", 12),
    width=30,
    command=exit_app
)
exit_button.pack(pady=8)


# Start the application's event loop
root.mainloop()