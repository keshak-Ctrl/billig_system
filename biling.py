import sqlite3
from scanner import scan_barcode
from generate_bill import generate_pdf

cart = []

def get_product(barcode):

    conn = sqlite3.connect("database/products.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name,price FROM products WHERE barcode=?",
        (barcode,)
    )

    product = cursor.fetchone()

    conn.close()
    return product


while True:

    print("\n1 Scan product")
    print("2 Checkout")

    choice = input("Select: ")

    if choice == "1":

        barcode = scan_barcode()
        product = get_product(barcode)

        if product:
            name, price = product
            cart.append((name, price))
            print(name, price)

        else:
            print("Product not found")

    elif choice == "2":

        total = sum(p[1] for p in cart)

        if len(cart) >= 10:
            discount = total * 0.10
        else:
            discount = 0

        final_total = total - discount

        print("Total:", total)
        print("Discount:", discount)
        print("Final:", final_total)

        generate_pdf(cart, total, discount, final_total)

        break