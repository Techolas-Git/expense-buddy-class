# Contributing to expense-buddy

`main` is protected: nobody pushes to it directly. Every change goes through a pull request with one approving review.

1. `git switch main` and `git pull`
2. `git switch -c feature/<short-name>` (e.g. `feature/monthly-summary`)
3. Make one change. Add at least 2 tests in `tests/`.
4. Run `pytest` until everything passes.
5. `git add` only the files you changed, then `git commit -m "Add monthly summary command"`
6. `git push -u origin feature/<short-name>`
7. On GitHub, open a pull request. Fill in the template: what, why, how to test.
8. Request your assigned reviewer. Reply to every comment, push fixes to the same branch.
9. Merge once approved, then `git switch main` and `git pull`.
