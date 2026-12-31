"""Expense tracker CLI.

Add expenses, view them grouped by category, and see the total.
Expenses are saved to expenses.json next to this script, so
they are still there the next time you run it.
"""

import json
import math
from collections import defaultdict
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).with_name("expenses.json")


def load_expenses():
    if not DATA_FILE.exists():
        return []
    try:
        expenses = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("Warning: expenses.json is corrupted, starting fresh.")
        return []
    if not isinstance(expenses, list):
        print("Warning: expenses.json is corrupted, starting fresh.")
        return []
    clean = []
    for expense in expenses:
        if not isinstance(expense, dict):
            continue
        amount = expense.get("amount")
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            continue
        if not math.isfinite(amount) or amount <= 0:
            continue
        if not isinstance(expense.get("category"), str):
            continue
        if not isinstance(expense.get("date"), str):
            continue
        if not isinstance(expense.get("note"), str):
            expense = dict(expense, note="")
        clean.append(expense)
    return clean


def save_expenses(expenses):
    DATA_FILE.write_text(json.dumps(expenses, indent=2), encoding="utf-8")


def add_expense(expenses):
    category = input("Category (e.g. Food, Transport, Books): ").strip().title()
    note = input("What was it for? ").strip()
    try:
        amount = float(input("Amount (Tk): "))
    except ValueError:
        print("Amount must be a number.")
        return
    if not category or not math.isfinite(amount) or amount <= 0:
        print("Category cannot be empty and amount must be positive.")
        return

    expenses.append({
        "date": date.today().isoformat(),
        "category": category,
        "note": note,
        "amount": round(amount, 2),
    })
    save_expenses(expenses)
    print(f"Added {amount:.2f} Tk under {category}.")


def show_summary(expenses):
    if not expenses:
        print("No expenses yet. Add one first!")
        return

    by_category = defaultdict(float)
    for expense in expenses:
        by_category[expense["category"]] += expense["amount"]

    print("\nExpenses by category:")
    for category, total in sorted(by_category.items(), key=lambda item: -item[1]):
        print(f"  {category:<15} {total:>10.2f} Tk")
    print(f"  {'TOTAL':<15} {sum(by_category.values()):>10.2f} Tk")

    print("\nMost recent expenses:")
    for expense in expenses[-5:]:
        print(f"  {expense['date']}  {expense['category']:<12} "
              f"{expense['amount']:>8.2f} Tk  {expense['note']}")


def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add expense")
        print("2. View summary")
        print("3. Quit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_summary(expenses)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
