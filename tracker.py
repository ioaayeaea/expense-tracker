
# Project: Expense Tracker
# Installment: 7
# Author: Fiona Caye Calleja
# Remembers and Never Crashes

import csv
import os

FILE_NAME = "expenses.csv"


def calculate_tax(subtotal, tax_percent):
    return subtotal * tax_percent


def size_message(amount):
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    return "Small expense."


def ask_number(prompt):
    while True:
        value = input(prompt).strip()

        try:
            number = float(value)

            if number < 0:
                print("Please enter a non-negative number.")
                continue

            return number
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def clean_text(value):
    return " ".join(value.strip().split())


def load_expenses():
    expenses = []

    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            for row in reader:
                if not row or len(row) != 3:
                    continue

                item, amount_text, category = row

                try:
                    amount = float(amount_text.strip())
                    if amount < 0:
                        continue
                except ValueError:
                    continue

                item = clean_text(item.replace(",", ""))
                category = clean_text(category).lower()

                if item and category:
                    expenses.append({
                        "item": item,
                        "amount": amount,
                        "category": category
                    })

    except FileNotFoundError:
        print("No saved expenses yet.")
        return expenses

    print(f"Loaded {len(expenses)} saved expenses.")
    return expenses


def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        for expense in expenses:
            writer.writerow([
                expense["item"],
                expense["amount"],
                expense["category"]
            ])


def show_header():
    print("=" * 40)
    print("            EXPENSE TRACKER")
    print("       Know where your money goes.")
    print("          INSTALLMENT 7")
    print("=" * 40)


def show_menu():
    print("""
========== MAIN MENU ==========
[1] Add an expense
[2] View all expenses
[3] Show total spent
[4] Exit
===============================
""")


def add_expense(expenses):
    item = clean_text(input("Item? ").replace(",", ""))

    if not item:
        print("Item name cannot be empty.")
        return

    amount = ask_number("Amount? ")

    category = clean_text(input("Category? ")).lower()

    if not category:
        print("Category cannot be empty.")
        return

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses(expenses)

    print(size_message(amount))


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    for number, expense in enumerate(expenses, start=1):
        print(
            f"{number}. {expense['item']} "
            f"({expense['category']}): "
            f"${expense['amount']:.2f}"
        )


def show_summary(expenses, tax_percent, budget):
    count = len(expenses)
    subtotal = sum(expense["amount"] for expense in expenses)
    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax
    left = budget - grand_total

    print(f"Expenses:     {count}")
    print(f"Subtotal:     ${subtotal:.2f}")
    print(f"Tax ({tax_percent * 100:.1f}%): ${tax:.2f}")
    print(f"Grand total:  ${grand_total:.2f}")

    if grand_total > budget:
        print(f"Over budget by ${grand_total - budget:.2f}!")
    elif grand_total > budget * 0.90:
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")


def main():
    show_header()

    expenses = load_expenses()

    name = clean_text(input("What's your name? ")).title()
    tax_rate = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    tax_percent = tax_rate / 100

    print(f"Welcome, {name}!")

    while True:
        show_menu()

        try:
            choice = int(input("Choose 1-4: ").strip())
        except ValueError:
            print("Please choose 1, 2, 3 or 4.")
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
            print("Please choose 1, 2, 3 or 4.")

    print("-" * 40)
    print("Made by: Fiona Caye Calleja | Installment 7")


if __name__ == "__main__":
    main()
