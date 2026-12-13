def get_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue
        if 0 <= amount < float("inf"):
            return amount
        else:
            print("Please enter zero or a positive number.")


def get_count(prompt):
    while True:
        try:
            count = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if count > 0:
            return count
        else:
            print("Please enter at least 1.")


def main():
    print("=== Monthly Budget Calculator ===")
    name = input("What is your name? ").strip()
    income = get_amount("Enter your monthly income: $")
    count = get_count("How many expenses do you have? ")

    expenses = {}
    for number in range(1, count + 1):
        label = input(f"\nName of expense {number}: ").strip() or f"Expense {number}"
        cost = get_amount(f"Cost of {label}: $")
        expenses[label] = expenses.get(label, 0) + cost

    total = sum(expenses.values())
    remaining = income - total

    print(f"\n=== Budget Summary for {name} ===")
    for label, cost in expenses.items():
        print(f"{label:<20} ${cost:>10,.2f}")
    print("-" * 32)
    print(f"{'Income':<20} ${income:>10,.2f}")
    print(f"{'Total expenses':<20} ${total:>10,.2f}")
    print(f"{'Remaining':<20} ${remaining:>10,.2f}")

    if remaining >= 0:
        print("\nNice work, you are within your budget.")
    else:
        print(f"\nYou are over budget by ${-remaining:,.2f}.")


if __name__ == "__main__":
    main()
