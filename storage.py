"""Load and save the expenses file."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "expenses.json"


def load():
    """Return the list of expenses, or an empty list if there is no file yet."""
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE) as f:
        return json.load(f)


def save(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)
