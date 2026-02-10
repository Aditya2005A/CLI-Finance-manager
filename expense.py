from models import Expense, Category, session

def add_expense():
    print("\n--- Add New Expense ---")

    title = input("Title: ")
    amount = float(input("Amount: "))
    date = input("Date (YYYY-MM-DD): ")
    cat = input("Category: ")

    # Check category exist karti hai ya nahi
    category = session.query(Category).filter_by(name=cat).first()

    if not category:
        category = Category(name=cat)
        session.add(category)
        session.commit()

    exp = Expense(
        title=title,
        amount=amount,
        date=date,
        category_id=category.id
    )

    session.add(exp)
    session.commit()

    print("Expense Added Successfully!")

def view_expenses():
    print("\n--- All Expenses ---")

    data = session.query(Expense).all()

    for e in data:
        print(f"{e.id} | {e.title} | {e.amount} | {e.date}")


def search_by_date():
    print("\n--- Search Expense By Date ---")

    d = input("Enter Date (YYYY-MM-DD): ")

    data = session.query(Expense).filter_by(date=d).all()

    if not data:
        print("No expense found on this date")
        return

    for e in data:
        print(f"{e.id} | {e.title} | {e.amount} | {e.date}")

