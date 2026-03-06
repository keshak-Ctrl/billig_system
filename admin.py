import sqlite3
from scanner import scan_barcode

def add_product():

    barcode = scan_barcode()
    print("Barcode:", barcode)

    name = input("Enter product name: ")
    price = float(input("Enter price: "))

    conn = sqlite3.connect("database/products.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT OR REPLACE INTO products VALUES(?,?,?)",
        (barcode, name, price)
    )

    conn.commit()
    conn.close()

    print("Product added successfully")

add_product()