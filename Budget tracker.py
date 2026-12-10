def get_budget_info():
    print("=== Student Budget Information ===")
    name = input("Student Name: ")
    budget = float(input("Monthly Budget (SAR): "))
    num_items = int(input("Number of items: "))
    print(f"\nStudent: {name} | Monthly Budget: {budget:.2f} SAR")
    return budget, num_items

def track_expenses(budget, num_items):
    print("\n=== Expense Tracking ===")
    total_spent = 0.0
    for item_number in range(1, num_items + 1):
        print(f"\nItem {item_number}")
        item_name = input("Item Name: ")
        price = float(input("Item Price (SAR): "))
        if price <= 0:
            print("WARNING: Invalid price. Item skipped.")
        else:
            total_spent += price
            remaining = budget - total_spent
            print(f"Added: {item_name} ({price:.2f} SAR) | Remaining: {remaining:.2f} SAR")
    remaining_balance = budget - total_spent
    print("\n=== Budget Summary ===")
    print(f"Total Spent: {total_spent:.2f} SAR")
    print(f"Remaining Balance: {remaining_balance:.2f} SAR")
    if remaining_balance > 0:
        print("Result: Your budget is sufficient with savings left.")
    elif remaining_balance == 0:
        print("Result: Your budget is exact (0.00 SAR remaining).")
    else:
        print("WARNING: You have exceeded your monthly budget!")

budget, num_items = get_budget_info()
track_expenses(budget, num_items)
