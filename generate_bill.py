from reportlab.pdfgen import canvas
import datetime

def generate_pdf(cart,total,discount,final_total):

    filename = f"bills/bill_{datetime.datetime.now().timestamp()}.pdf"

    c = canvas.Canvas(filename)

    y = 800
    c.drawString(200, y, "SUPERMARKET BILL")
    y -= 40

    for item in cart:
        name, price = item
        c.drawString(100, y, f"{name}  -  £{price}")
        y -= 20

    y -= 20
    c.drawString(100, y, f"Total: £{total}")

    y -= 20
    c.drawString(100, y, f"Discount: £{discount}")

    y -= 20
    c.drawString(100, y, f"Final Total: £{final_total}")

    c.save()

    print("Bill saved:", filename)