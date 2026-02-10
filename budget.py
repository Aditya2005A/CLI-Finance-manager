from models import engine
from sqlalchemy import text

def set_budget():
    month = input("Enter Month (YYYY-MM): ")
    limit = float(input("Enter Budget Limit: "))

    q = text("INSERT INTO budgets(month, limit) VALUES(:m, :l)")

    with engine.connect() as conn:
        conn.execute(q, {"m": month, "l": limit})
        conn.commit()

    print("Budget Saved!")


def check_budget():
    month = input("Enter Month (YYYY-MM): ")

    q1 = text("""
        SELECT SUM(amount) FROM expenses
        WHERE date LIKE :m
    """)

    q2 = text("""
        SELECT limit FROM budgets
        WHERE month = :m
    """)

    with engine.connect() as conn:
        spent = conn.execute(q1, {"m": month + "%"}).fetchone()[0]
        limit = conn.execute(q2, {"m": month}).fetchone()

    spent = spent or 0

    if not limit:
        print("No budget set for this month")
        return

    limit = limit[0]

    print(f"Spent: {spent}")
    print(f"Limit: {limit}")

    if spent > limit:
        print("⚠ ALERT: Budget Exceeded!")
    else:
        print("✅ Within Budget")
