"""Asking the user for a new expense."""

CATEGORIES = ["food", "travel", "rent", "phone", "study", "shopping", "other"]


def ask_for_expense():
    """Ask for each field and return one expense dictionary."""
    date = input("Date (YYYY-MM-DD): ").strip()
    item = input("What did you spend on? ").strip()
    category = input(f"Category {CATEGORIES}: ").strip().lower()
    if category not in CATEGORIES:
        category = "other"
    amount = float(input("Amount (₹): ").strip())
    return {"date": date, "item": item, "category": category, "amount": amount}
