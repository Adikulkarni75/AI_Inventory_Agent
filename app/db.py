import sqlite3

def get_connection():
    return sqlite3.connect("inventory.db")

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT,
        category TEXT,
        price REAL,
        stock INTEGER,
        description TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_sample_data():
    conn = get_connection()
    cursor = conn.cursor()

    products = [
        ("Laptop", "Electronics", 50000, 10, "High performance laptop"),
        ("Mouse", "Electronics", 500, 50, "Wireless mouse"),
        ("Keyboard", "Electronics", 1500, 30, "Mechanical keyboard"),
        ("Monitor", "Electronics", 12000, 5, "24 inch display"),
        ("Power Supply", "Hardware", 3000, 8, "220V compatible PSU")
    ]

    cursor.executemany("""
    INSERT INTO products (name, category, price, stock, description)
    VALUES (?, ?, ?, ?, ?)
    """, products)

    conn.commit()
    conn.close()