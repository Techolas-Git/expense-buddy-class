"""Reports: list, totals by category, biggest expenses."""


def list_expenses(data):
    print(f"{len(data)} expenses")
    for i in range(1, len(data)):
        e = data[i]
        print(f"{i:>2}. {e['date']}  {e['item']:<26} ₹{e['amount']:>9.2f}")


def totals_by_category(data):
    """Return a dictionary: category -> total amount."""
    totals = {}
    for e in data:
        totals[e["category"]] = totals[e["category"]] + e["amount"]
    return totals


def print_totals(data):
    totals = totals_by_category(data)
    for category in sorted(totals):
        print(f"{category:<8} ₹{totals[category]:>9.2f}")
    print(f"{'TOTAL':<8} ₹{sum(totals.values()):>9.2f}")


def by_amount(expense):
    """Used by sorted(): sort expenses by their amount."""
    return expense["amount"]


def print_top(data, count):
    biggest = sorted(data, key=by_amount, reverse=True)
    for e in biggest[:count]:
        print(f"₹{e['amount']:>9.2f}  {e['item']}")
