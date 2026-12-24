# Expense & Split-Bill Tracker

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Collections](https://img.shields.io/badge/Library-collections-6C63FF?style=for-the-badge)

A Python command-line app to track group spending, split bills and calculate each person's net balance.

## Features

- Add an expense with payer, amount, category and participants.
- Calculate equal shares using whole cents and distribute rounding remainders consistently.
- Display total spending, positive/negative balances, category totals and the five most recent expenses.

## Run locally

Requires Python 3. No external dependencies.

```bash
git clone https://github.com/Prince-1771/expense-split-bill-tracker.git
cd expense-split-bill-tracker
python bill_tracker.py
```

Choose 1 to add an expense, 2 to view the summary, or 3 to quit.

**Example:** Alex pays $30 for Alex, Sam and Jamie. Each share is $10; Alex's balance is +$20 and the others' balances are -$10 each.

## Python concepts

Sets, dictionaries, lists, functions, iteration, exception handling, `Counter`, `defaultdict` and `deque`. Data is held in memory for the current session; this is an educational prototype, not a payment service.

**Author:** [Prince Patel](https://github.com/Prince-1771)

