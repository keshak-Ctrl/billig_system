import sqlite3

conn = sqlite3.connect("database/products.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS products(
barcode TEXT PRIMARY KEY,
name TEXT,
price REAL
)
""")

conn.commit()
conn.close()

print("Database ready")