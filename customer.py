import cv2
from pyzbar.pyzbar import decode
import sqlite3
from fpdf import FPDF

conn = sqlite3.connect("database.db")
cur = conn.cursor()

cart = []

cap = cv2.VideoCapture(0)

print("Customer mode: scan products")

while True:
    ret, frame = cap.read()

    for barcode in decode(frame):
        code = barcode.data.decode("utf-8")

        cur.execute("SELECT name,price FROM products WHERE barcode=?", (code,))
        result = cur.fetchone()

        if result:
            name, price = result
            cart.append((name, price))
            print(f"Added {name} £{price}")

        else:
            print("Product not found")

    cv2.imshow("Customer Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

# billing
total = sum(price for name, price in cart)

discount = 0
if len(cart) >= 10:
    discount = total * 0.10

final = total - discount

# PDF bill
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)

pdf.cell(200,10,"STORE BILL",ln=True,align="C")

for name, price in cart:
    pdf.cell(200,10,f"{name} - £{price}",ln=True)

pdf.cell(200,10,f"Total: £{total}",ln=True)
pdf.cell(200,10,f"Discount: £{discount}",ln=True)
pdf.cell(200,10,f"Final: £{final}",ln=True)

pdf.output("bill.pdf")

print("Bill generated")