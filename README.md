# Personal Expense Tracker with CSV

A beginner-friendly Python command-line project that records expenses and stores them in a CSV file.

## Features
- Add expenses with date, category, description, and amount.
- View all saved expenses.
- Filter expenses by category or month.
- View spending totals by category, grand total, and biggest single expense.
- Validate dates and amounts.
- Keep data saved in `expenses.csv` between program runs.

## Requirements
- Python 3.10 or newer
- No external packages are required.

## How to run
1. Keep `main.py` and `expenses.csv` in the same folder.
2. Open the folder in VS Code.
3. Open the terminal.
4. Run:

   ```bash
   python main.py
   ```

## CSV format
The file uses these columns:

`date,category,description,amount`

Dates use `YYYY-MM-DD`. The included rows are fictional sample data for testing only.

## Menu
1. Add Expense
2. View All Expenses
3. Filter Expenses
4. Expense Summary
5. Quit

## Learning outcomes
This project practices Python functions, loops, conditionals, input validation, the `csv` module, `datetime`, dictionaries, and category totals.

## Note
All included expense records are made-up examples. Do not enter real bank details or sensitive financial information.
