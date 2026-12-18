import pandas as pd
import matplotlib.pyplot as plt
from src.db import get_connection
from src.config import REPORTS_DIR

QUERIES = {
    "sales_by_month": """
        SELECT DATE_FORMAT(order_date, '%Y-%m') AS sales_month,
               ROUND(SUM(quantity * unit_price), 2) AS revenue
        FROM orders WHERE status='Completed'
        GROUP BY DATE_FORMAT(order_date, '%Y-%m')
        ORDER BY sales_month
    """,
    "sales_by_category": """
        SELECT p.category, SUM(o.quantity) AS units_sold,
               ROUND(SUM(o.quantity * o.unit_price), 2) AS revenue
        FROM orders o JOIN products p ON o.product_id=p.product_id
        WHERE o.status='Completed'
        GROUP BY p.category ORDER BY revenue DESC
    """,
    "top_customers": """
        SELECT c.customer_name, c.city,
               COUNT(o.order_id) AS order_count,
               ROUND(SUM(o.quantity * o.unit_price), 2) AS total_spent
        FROM customers c JOIN orders o ON c.customer_id=o.customer_id
        WHERE o.status='Completed'
        GROUP BY c.customer_id, c.customer_name, c.city
        ORDER BY total_spent DESC LIMIT 10
    """,
    "top_products": """
        SELECT p.product_name, SUM(o.quantity) AS units_sold,
               ROUND(SUM(o.quantity * o.unit_price), 2) AS revenue
        FROM orders o JOIN products p ON o.product_id=p.product_id
        WHERE o.status='Completed'
        GROUP BY p.product_id, p.product_name
        ORDER BY revenue DESC
    """,
    "sales_by_region": """
        SELECT c.region, ROUND(SUM(o.quantity * o.unit_price), 2) AS revenue
        FROM orders o JOIN customers c ON o.customer_id=c.customer_id
        WHERE o.status='Completed'
        GROUP BY c.region ORDER BY revenue DESC
    """
}

def main():
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    connection = get_connection()
    try:
        results = {}
        for name, query in QUERIES.items():
            df = pd.read_sql(query, connection)
            df.to_csv(REPORTS_DIR / f"{name}.csv", index=False)
            results[name] = df
            print(f"Created reports/{name}.csv ({len(df)} rows)")

        monthly = results["sales_by_month"]
        if not monthly.empty:
            plt.figure(figsize=(9, 5))
            plt.plot(monthly["sales_month"], monthly["revenue"], marker="o")
            plt.title("Monthly Sales Revenue")
            plt.xlabel("Month")
            plt.ylabel("Revenue")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig(REPORTS_DIR / "monthly_sales.png", dpi=150)
            plt.close()
            print("Created reports/monthly_sales.png")

        print("\nReport export completed.")
    finally:
        connection.close()

if __name__ == "__main__":
    main()
