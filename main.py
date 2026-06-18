expenses = []

while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expenses")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        amount = float(input("Enter expense amount: "))
        expenses.append(amount)
        print("Expense added successfully!")
    elif choice == "2":
        print("\nExpenses:")
        print(expenses)
    elif choice == "3":
        total = sum(expenses)
        print("Total Expenses:", total)
    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid Option!")