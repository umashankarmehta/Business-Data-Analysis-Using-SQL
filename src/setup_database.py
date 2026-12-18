import csv
from pathlib import Path
from mysql.connector import Error
from src.config import DB_CONFIG, DB_NAME, DATA_DIR
from src.db import get_connection

def create_database():
    connection = get_connection(with_database=False)
    cursor = connection.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`")
    cursor.close()
    connection.close()
    print(f"Database '{DB_NAME}' is ready.")

def create_tables():
    connection = get_connection()
    cursor = connection.cursor()
    statements = [
        """CREATE TABLE IF NOT EXISTS customers (
            customer_id INT PRIMARY KEY,
            customer_name VARCHAR(100) NOT NULL,
            email VARCHAR(150) NOT NULL UNIQUE,
            city VARCHAR(80) NOT NULL,
            region VARCHAR(50) NOT NULL
        )""",
        """CREATE TABLE IF NOT EXISTS products (
            product_id INT PRIMARY KEY,
            product_name VARCHAR(100) NOT NULL,
            category VARCHAR(60) NOT NULL,
            unit_price DECIMAL(10,2) NOT NULL
        )""",
        """CREATE TABLE IF NOT EXISTS orders (
            order_id INT PRIMARY KEY,
            customer_id INT NOT NULL,
            product_id INT NOT NULL,
            order_date DATE NOT NULL,
            quantity INT NOT NULL,
            unit_price DECIMAL(10,2) NOT NULL,
            status VARCHAR(30) NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )"""
    ]
    for statement in statements:
        cursor.execute(statement)
    connection.commit()
    cursor.close()
    connection.close()
    print("Tables created: customers, products, orders.")

def load_csv(table, filename, columns, update_columns):
    path = DATA_DIR / filename
    connection = get_connection()
    cursor = connection.cursor()
    with path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        names = ", ".join(columns)
        placeholders = ", ".join(["%s"] * len(columns))
        updates = ", ".join(f"{col}=VALUES({col})" for col in update_columns)
        query = f"INSERT INTO {table} ({names}) VALUES ({placeholders}) ON DUPLICATE KEY UPDATE {updates}"
        rows = [tuple(row[col] for col in columns) for row in reader]
        if rows:
            cursor.executemany(query, rows)
    connection.commit()
    print(f"Loaded {len(rows)} rows into {table}.")
    cursor.close()
    connection.close()

def main():
    try:
        create_database()
        create_tables()
        load_csv("customers", "customers.csv",
                 ["customer_id", "customer_name", "email", "city", "region"],
                 ["customer_name", "email", "city", "region"])
        load_csv("products", "products.csv",
                 ["product_id", "product_name", "category", "unit_price"],
                 ["product_name", "category", "unit_price"])
        load_csv("orders", "orders.csv",
                 ["order_id", "customer_id", "product_id", "order_date", "quantity", "unit_price", "status"],
                 ["customer_id", "product_id", "order_date", "quantity", "unit_price", "status"])
        print("\nSetup completed successfully.")
    except (RuntimeError, Error, OSError, KeyError) as exc:
        print(f"Setup failed: {exc}")
        raise SystemExit(1)

if __name__ == "__main__":
    main()
