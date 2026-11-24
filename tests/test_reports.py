"""Tests for reports.py. Run from the repo folder: pytest -v"""
import reports

SAMPLE = [
    {"date": "2026-12-01", "item": "Metro top-up", "category": "travel", "amount": 200},
    {"date": "2026-12-01", "item": "Thattukada lunch", "category": "food", "amount": 90},
    {"date": "2026-12-03", "item": "Biryani", "category": "food", "amount": 260},
]


def test_totals_by_category():
    assert reports.totals_by_category(SAMPLE) == {"travel": 200, "food": 350}


def test_totals_of_empty_list():
    assert reports.totals_by_category([]) == {}


def test_list_shows_every_expense(capsys):
    reports.list_expenses(SAMPLE)
    out = capsys.readouterr().out
    assert "3 expenses" in out
    assert "Metro top-up" in out          # the first one was missing in the F1.10 version
    assert "Biryani" in out


def test_top_is_biggest_first(capsys):
    reports.print_top(SAMPLE, 1)
    out = capsys.readouterr().out
    assert "Biryani" in out               # ₹260 is the biggest
    assert "Metro top-up" not in out
