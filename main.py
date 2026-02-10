from expense import add_expense, view_expenses, search_by_date
from report import category_report
from budget import set_budget, check_budget

while True:
    print("""
    1. Add Expense
    2. View Expenses
    3. Search by Date
    4. Category Report
    5. Set Monthly Budget
    6. Check Budget
    7. Exit
    """)

    ch = input("Enter choice: ")

    if ch == "1":
        add_expense()

    elif ch == "2":
        view_expenses()

    elif ch == "3":
        search_by_date()

    elif ch == "4":
        category_report()

    elif ch == "5":
        set_budget()

    elif ch == "6":
        check_budget()

    elif ch == "7":
        break

    else:
        print("Invalid Choice")
