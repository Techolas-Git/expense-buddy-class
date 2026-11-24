# expense-buddy

A small command-line app that helps students in Kochi keep track of where their money goes.

Python 3.10 or newer. The app uses built-in libraries only; the tests need `pytest` (see `requirements.txt`).

## Run it

```
cd expense-buddy
python3 main.py list          # every expense, numbered
python3 main.py totals        # total per category
python3 main.py top 3         # the 3 biggest expenses
python3 main.py add           # add one expense (asks you questions)
```

## Files

```
expense-buddy/
├── main.py          entry point
├── storage.py       load and save data/expenses.json
├── expenses.py      asking the user for a new expense
├── reports.py       list, totals and top
├── data/
│   └── expenses.json
└── tests/
    └── test_reports.py
```

## Run the tests

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

## Contributing

Read `CONTRIBUTING.md`, use the pull request template, and review with `CODE_REVIEW_CHECKLIST.md`.

## Fixed in F1.11–F1.15

The three issues users reported in F1.10 (missing first expense, `totals` crash, broken data after `add`) are fixed and covered by tests.
