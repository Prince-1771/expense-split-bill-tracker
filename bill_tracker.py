"""
Easy Expense & Split-Bill Tracker

Concepts used:
- variables and input
- list and dictionary
- set
- if / else
- while and for loops
- simple functions
"""


# Expense data is stored in a list.
expenses = []


def read_amount():
    """Ask for an amount until the user enters a positive number."""
    while True:
        try:
            amount = float(input("Amount: "))
            if amount > 0:
                return round(amount, 2)
            print("Amount must be greater than zero.")
        except ValueError:
            print("Please enter a valid number, such as 12.50.")


def add_expense():
    description = input("Expense description: ").strip()
    if description == "":
        description = "Expense"

    payer = input("Who paid? ").strip()
    if payer == "":
        print("Payer cannot be blank.")
        return

    amount = read_amount()

    category = input("Category (food, travel, other): ").strip()
    if category == "":
        category = "Other"
    category = category.title()

    names = input("Split between (comma-separated names): ").strip()

    participants = []
    if names == "":
        participants = [payer]
    else:
        for name in names.split(","):
            name = name.strip()
            if name != "" and name not in participants:
                participants.append(name)

    expenses.append({
        "description": description,
        "payer": payer,
        "amount": amount,
        "category": category,
        "participants": participants
    })

    print("Expense added successfully.")


def show_summary():
    if len(expenses) == 0:
        print("\nNo expenses recorded yet.")
        return

    total = 0
    paid = {}
    owed = {}
    category_totals = {}

    for expense in expenses:
        amount = expense["amount"]
        payer = expense["payer"]
        category = expense["category"]
        participants = expense["participants"]

        total = round(total + amount, 2)

        if payer not in paid:
            paid[payer] = 0
        paid[payer] = round(paid[payer] + amount, 2)

        if category not in category_totals:
            category_totals[category] = 0
        category_totals[category] = round(category_totals[category] + amount, 2)

        share = round(amount / len(participants), 2)
        for person in participants:
            if person not in owed:
                owed[person] = 0
            owed[person] = round(owed[person] + share, 2)

    people = set(paid.keys())
    people.update(owed.keys())

    print("\n--- Expense Summary ---")
    print("Total spent: $", format(total, ".2f"), sep="")

    print("\nBalances (positive = receive, negative = owes):")
    for person in sorted(people):
        person_paid = paid.get(person, 0)
        person_owed = owed.get(person, 0)
        balance = round(person_paid - person_owed, 2)
        print("  ", person, ": $", format(balance, "+.2f"), sep="")

    print("\nSpending by category:")
    for category in category_totals:
        print("  ", category, ": $", format(category_totals[category], ".2f"), sep="")

    print("\nRecent expenses:")
    recent_expenses = expenses[-5:]
    for expense in recent_expenses:
        print(
            "  ",
            expense["description"],
            " - $",
            format(expense["amount"], ".2f"),
            " (paid by ",
            expense["payer"],
            ")",
            sep=""
        )


def show_menu():
    print("\n==============================")
    print("Expense & Split-Bill Tracker")
    print("==============================")
    print("1. Add an expense")
    print("2. View summary")
    print("3. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_summary()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
