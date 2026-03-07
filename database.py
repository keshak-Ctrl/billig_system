import sqlite3

def create_database():
    conn = sqlite3.connect("database/products.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(
        barcode TEXT PRIMARY KEY,
        name TEXT,
        price REAL
    )
    """)

    conn.commit()
    conn.close()

create_database()