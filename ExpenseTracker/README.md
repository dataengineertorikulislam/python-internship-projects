# Expense Tracker

A simple expense tracker with a command-line version and a desktop GUI.
Built with Python, Tkinter and Matplotlib. Data is saved in a local JSON file.

## Features

- Add an expense (date, name, amount)
- View expenses from the last 7 days
- Date range report (start and end date included)
- Daily expenses bar chart for the last 7 days (GUI only)
- Delete expenses by date range, with a confirmation step
- Input checks for dates, names and amounts

## Requirements

- Python 3.x with Tkinter
- Matplotlib (only for the GUI chart): `pip install matplotlib`

## How to Run

```bash
python main.py   # command-line version
python gui.py    # desktop GUI version
```

Both versions use the same `expenses.json` file.

## Sample Output (CLI)

```
====== Last 7 Days Expenses ======
1. Lunch - 555.0 - 2026-12-19
2. Recharge  - 499.0 - 2026-12-19
----------------------------------
Total Expenses: 1054.0
Number of Expenses: 2
```

## Data Format

```json
{
    "name": "Lunch",
    "amount": 555.0,
    "date": "2026-12-19"
}
```

## Future Improvements

- Expense categories and filtering
- Export reports to CSV
- Monthly summaries
- Database storage (PostgreSQL or MySQL)
- Unit tests