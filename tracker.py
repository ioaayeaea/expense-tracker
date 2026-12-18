
# Project: Expense Tracker
# Installment: 6
# Author: Fiona Caye Calleja
# Functions Make It Organized


def get_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number < 0:
                print("Value cannot be negative.")
                continue
            return number
        except ValueError:
            print("Please enter a valid number.")


def show_menu():
    print("\n========== MAIN MENU ==========")
    print("[1] Add an expense")
    print("[2] View all expenses")
    print("[3] Show total spent")
    print("[4] Exit")
    print("===============================")


def add_expense(expenses):
    amount = get_number("Amount? ")
    expenses.append(amount)

    if amount > 200:
        print("Huge expense - are you sure?")
    elif amount > 100:
        print("Big expense.")
    elif amount > 50:
        print("Moderate expense.")
    else:
        print("Small expense.")

    print("Expense added successfully!")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n========== ALL EXPENSES ==========")

    for number, amount in enumerate(expenses, start=1):
        print(f"Expense {number}: ${amount:.2f}")

    print("==================================")


def show_summary(expenses, tax_percent, budget):
    subtotal = sum(expenses)
    count = len(expenses)
    tax = subtotal * tax_percent
    grand_total = subtotal + tax
    left = budget - grand_total

    print("\n" + "-" * 40)
    print("SUMMARY")
    print(f"{'Expense count:':<24}{count:>12}")
    print(f"{'Subtotal:':<24}${subtotal:>11.2f}")
    print(f"{'Tax:':<24}${tax:>11.2f}")
    print(f"{'Grand total:':<24}${grand_total:>11.2f}")

    if grand_total > budget:
        print(f"Over budget by ${grand_total - budget:.2f}!")
    elif grand_total > budget * 0.90:
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")

    print("-" * 40)


def main():
    print("=" * 40)
    print("            EXPENSE TRACKER")
    print("       Know where your money goes.")
    print("          INSTALLMENT 6")
    print("=" * 40)

    name = input("What's your name? ")
    tax_rate = get_number("Tax rate %? ")
    budget = get_number("Your budget? ")

    tax_percent = tax_rate / 100
    expenses = []

    print(f"Welcome, {name}!")

    while True:
        show_menu()

        try:
            choice = int(input("Choose 1-4: "))
        except ValueError:
            print("Please choose 1, 2, 3, or 4.")
            continue

        if choice == 1:
            add_expense(expenses)
        elif choice == 2:
            view_expenses(expenses)
        elif choice == 3:
            show_summary(expenses, tax_percent, budget)
        elif choice == 4:
            print(f"Goodbye, {name}!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")

    print("Made by: Fiona Caye Calleja | Installment 6")


if __name__ == "__main__":
    main()
