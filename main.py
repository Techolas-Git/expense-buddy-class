"""expense-buddy: track where your money goes.

Usage: python3 main.py list | totals | top N | add
"""
import sys

import storage
import expenses
import reports


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return

    command = sys.argv[1]
    data = storage.load()

    if command == "list":
        reports.list_expenses(data)
    elif command == "totals":
        reports.print_totals(data)
    elif command == "top":
        count = 3
        if len(sys.argv) > 2:
            count = int(sys.argv[2])
        reports.print_top(data, count)
    elif command == "add":
        new = expenses.ask_for_expense()
        data.append(new)
        storage.save(data)
        print(f"Saved {new['item']}.")
    else:
        print(f"Unknown command: {command}")
        print(__doc__)


if __name__ == "__main__":
    main()
