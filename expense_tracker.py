import datetime


def show_menu():
    print("\n==== Expense Tracker ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Delete Expense")
    print("5. Search by Category")
    print("6. Category Totals")
    print("7. Monthly Summary")
    print("8. Exit")

expenses = []

try:                                #File → Read → Split → Convert → Store in List
                                    #📄 → 🔍 → ✂️ → 🔢 → 📦
    with open("expenses.txt", "r") as f:
        for line in f:
            amount, category, date = line.strip().split(",")
            expenses.append((float(amount), category, date))
except FileNotFoundError:
    pass

print(expenses)         #to see old data is loaded

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        try:
           amount = float(input("Enter amount: "))
        except ValueError:
           print("Please enter a valid number")
           continue
       
        category = input("Enter category (food/travel/etc): ")
        date = datetime.date.today()
        expense=(amount, category, date)
        expenses.append(expense)
        with open("expenses.txt","a")as f:
            f.write(f"{amount},{category},{date}\n")

    elif choice == "2":
        if not expenses:
            print("No expenses found")
        else:
            for i, exp in enumerate(expenses):
                print(f"{i+1}. Amount: {exp[0]}, Category: {exp[1]}, Date: {exp[2]}")

    elif choice == "3":
        total=0

        for exp in expenses:
            total+=exp[0]
        print("Total:", total)
    
    elif choice == "4":
        for i, exp in enumerate(expenses):
            print(f"{i+1}. Amount: {exp[0]}, Category: {exp[1]}, Date: {exp[2]}")

        delete_index = int(input("Enter number to delete: ")) - 1

        if 0 <= delete_index < len(expenses):
            deleted = expenses.pop(delete_index)
            print("Deleted:", deleted)

            with open("expenses.txt", "w") as f:
                for exp in expenses:
                    f.write(f"{exp[0]},{exp[1]},{exp[2]}\n")
        else:
            print("Invalid number")


    elif choice == "5":
        search = input("Enter category to search: ")

        found = False
        for exp in expenses:
            if exp[1].lower() == search.lower():
                print(f"Amount: {exp[0]}, Date: {exp[2]}")
                found = True

        if not found:
            print("No records found")

    elif choice == "6":
        category_totals = {}

        for exp in expenses:
            category = exp[1]
            amount = exp[0]

            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

        print("\nCategory-wise Totals:")
        for category, total in category_totals.items():
            print(f"{category}: {total}")

    elif choice == "7":
        import datetime

        current_month = datetime.date.today().month
        current_year = datetime.date.today().year

        monthly_total = 0

        for exp in expenses:
            expense_date = datetime.datetime.strptime(str(exp[2]), "%Y-%m-%d").date()

            if expense_date.month == current_month and expense_date.year == current_year:
                monthly_total += exp[0]

        print(f"Total spent this month: {monthly_total}")

    elif choice == "8":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
