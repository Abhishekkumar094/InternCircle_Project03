import csv
from datetime import datetime
from pathlib import Path

CSV_FILE = Path(__file__).with_name("expenses.csv")
FIELDNAMES = ["date", "category", "description", "amount"]


def ensure_csv_exists():
    """Create the CSV file with a header if it does not exist."""
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def get_valid_date():
    while True:
        date_text = input("Date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return date_text
        except ValueError:
            print("Invalid date. Use a real date in YYYY-MM-DD format.")


def get_valid_amount():
    while True:
        amount_text = input("Amount: ").strip()
        try:
            amount = float(amount_text)
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            return round(amount, 2)
        except ValueError:
            print("Invalid amount. Enter a number, for example 125.50.")


def read_expenses():
    ensure_csv_exists()
    expenses = []
    try:
        with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    datetime.strptime(row["date"], "%Y-%m-%d")
                    amount = float(row["amount"])
                    if amount <= 0 or not row["category"].strip():
                        continue
                    expenses.append({
                        "date": row["date"],
                        "category": row["category"].strip(),
                        "description": row["description"].strip(),
                        "amount": amount
                    })
                except (ValueError, TypeError, KeyError):
                    # Skip malformed rows instead of crashing.
                    continue
    except (OSError, csv.Error) as error:
        print(f"Could not read expenses file: {error}")
    return expenses


def add_expense():
    print("\n--- ADD EXPENSE ---")
    date = get_valid_date()
    category = input("Category (e.g. Food, Travel): ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Category: ").strip()

    description = input("Description: ").strip()
    amount = get_valid_amount()

    ensure_csv_exists()
    try:
        with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writerow({
                "date": date,
                "category": category.title(),
                "description": description,
                "amount": f"{amount:.2f}"
            })
        print("Expense saved successfully.")
    except OSError as error:
        print(f"Could not save expense: {error}")


def display_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
