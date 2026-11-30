import csv
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors

filename = "sales.csv"

sales = []
total_revenue = 0
total_quantity = 0

with open(filename, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["Product"]
        quantity = int(row["Quantity"])
        price = float(row["Price"])

        revenue = quantity * price

        sales.append([product, quantity, price, revenue])

        total_revenue += revenue
        total_quantity += quantity

pdf = canvas.Canvas("sales_report.pdf", pagesize=A4)

pdf.setTitle("Sales Report")

pdf.setFont("Helvetica-Bold", 20)
pdf.drawString(50, 800, "MONTHLY SALES REPORT")

pdf.setFont("Helvetica", 12)
pdf.drawString(50, 770, "Product Sales Summary")

pdf.setFont("Helvetica-Bold", 11)
pdf.drawString(50, 730, "Product")
pdf.drawString(200, 730, "Quantity")
pdf.drawString(300, 730, "Price")
pdf.drawString(420, 730, "Revenue")

y = 700

pdf.setFont("Helvetica", 10)

for item in sales:
    pdf.drawString(50, y, item[0])
    pdf.drawString(200, y, str(item[1]))
    pdf.drawString(300, y, f"Rs. {item[2]:,.2f}")
    pdf.drawString(420, y, f"Rs. {item[3]:,.2f}")

    y -= 30

pdf.setStrokeColor(colors.grey)
pdf.line(50, y, 540, y)

y -= 40

pdf.setFont("Helvetica-Bold", 12)
pdf.drawString(50, y, f"Total Quantity: {total_quantity}")
pdf.drawString(50, y - 25, f"Total Revenue: Rs. {total_revenue:,.2f}")

pdf.save()

print("PDF Report Generated Successfully!")
print("Total Quantity:", total_quantity)
print("Total Revenue: Rs.", total_revenue)
