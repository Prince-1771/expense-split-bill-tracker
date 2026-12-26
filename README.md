# 💸 Expense & Split-Bill Tracker

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Level](https://img.shields.io/badge/Level-Beginner-0D9488?style=for-the-badge)

A simple command-line Python project that records shared expenses, divides bills among participants and calculates how much each person owes or should receive.

## Features

- Add expenses with a description, payer, amount, category and participants.
- Split expenses equally across the selected participants.
- Calculate balances as amount paid minus each person's share.
- Show total spending, category-wise spending and the five most recent expenses.
- Validate positive numeric amounts and ignore repeated participant names.

## Run locally

Requires Python 3. No external packages are needed.

```bash
git clone https://github.com/Prince-1771/expense-split-bill-tracker.git
cd expense-split-bill-tracker
python bill_tracker.py
```

Choose **1** to add an expense, **2** to view the summary, or **3** to exit.

## Example

Alex pays $30 for Alex, Sam and Jamie. Each share is $10, so the balances are:

```text
Alex:  $+20.00
Jamie: $-10.00
Sam:   $-10.00
```

Positive means the person should receive money; negative means the person owes money.

## Python concepts practiced

- Variables, data types, input and output
- Lists, dictionaries and sets
- Conditions, loops and functions
- String methods, rounding and basic exception handling

Data is stored in memory for the current session. Shares are rounded to two decimal places, so some divisions may have minor rounding differences. This is a learning project, not a real payment service.

**Author:** [Prince Patel](https://github.com/Prince-1771)
