# Personal Expense Tracker (Python + Tkinter + SQLite)

A desktop application to record income and expenses, review transaction history, and see your total income, expenses, and balance.

## Requirements
- Python 3.10 or newer
- VS Code
- No third-party Python packages are required. Tkinter and SQLite are included with most standard Python installations.

## Run in VS Code

1. Extract `personal_expense_tracker.zip`.
2. Open the `personal_expense_tracker` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Check Python:
   - macOS: `python3 --version`
   - Windows: `py --version` or `python --version`
5. Run the application:
   - macOS/Linux: `python3 main.py`
   - Windows: `py main.py` or `python main.py`

The app creates `expenses.db` automatically in the project folder on first run.

## Features
- Add income and expense transactions
- Choose a category
- Store amount, date, and description
- View transaction history
- Delete a selected transaction
- Automatically calculate total income, total expenses, and balance

## Project files
- `main.py` — Tkinter user interface and input validation
- `database.py` — SQLite database operations
- `expenses.db` — created automatically when the app first runs
- `.gitignore` — excludes local database and Python cache files

## Notes
- Enter dates in `YYYY-MM-DD` format, for example `2026-10-30`.
- The database is stored locally on your computer. Back up `expenses.db` if you need to preserve your records.
