# expense-buddy

A small command-line app that helps students in Kochi keep track of where their money goes.

Python 3.10 or newer, built-in libraries only.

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
└── data/
    └── expenses.json
```

## Known issues (reported by users)

1. **"The list is missing my first expense."** Reported by Anjali: `list` says 7 expenses but shows only 6.
2. **"`totals` crashes."** Reported by Arjun: it stops with an error every time.
3. **"After I add an expense, things break."** Reported by Meera: after `add`, `totals` and `top` stop working.
