from fpdf import FPDF
import datetime

def generate_bill(cart,total,discount,final):

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial",size=12)

    pdf.cell(200,10,"SMART STORE BILL",ln=True,align="C")

    date = datetime.datetime.now()

    pdf.cell(200,10,f"Date: {date}",ln=True)

    pdf.cell(200,10,"--------------------------",ln=True)

    for name,price in cart:
        pdf.cell(200,10,f"{name} - £{price}",ln=True)

    pdf.cell(200,10,"--------------------------",ln=True)

    pdf.cell(200,10,f"Total: £{total}",ln=True)
    pdf.cell(200,10,f"Discount: £{discount}",ln=True)
    pdf.cell(200,10,f"Final: £{final}",ln=True)

    filename = f"bills/bill_{date.timestamp()}.pdf"

    pdf.output(filename)

    print("Bill saved:", filename)