from models import engine
from sqlalchemy import text

def category_report():
    print("\n--- Category Wise Report ---")

    query = text("""
    SELECT c.name, SUM(e.amount)
    FROM categories c
    JOIN expenses e
    ON c.id = e.category_id
    GROUP BY c.name;
    """)

    with engine.connect() as conn:
        result = conn.execute(query)

        for row in result:
            print(f"{row[0]}  |  {row[1]}")
