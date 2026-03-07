import cv2
from pyzbar.pyzbar import decode
from database import connect_db
from bill_generator import generate_bill

cart = []
scanned=set()

cap = cv2.VideoCapture(0)

conn = connect_db()
cur = conn.cursor()

print("Scan products... press Q when finished")

while True:

    ret,frame = cap.read()

    for barcode in decode(frame):

        code = barcode.data.decode("utf-8")

        if code in scanned:
            continue

        scanned.add(code)

        cur.execute("SELECT name,price FROM products WHERE barcode=?", (code,))
        result = cur.fetchone()

        if result:

            name,price=result
            cart.append((name,price))

            print(f"Added {name} £{price}")

        else:
            print("Product not found")

    cv2.imshow("Customer Scanner",frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

conn.close()

# billing calculation
total=sum(price for name,price in cart)

discount=0

if len(cart)>=10:
    discount=total*0.10

final=total-discount

generate_bill(cart,total,discount,final)