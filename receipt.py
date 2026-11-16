from decimal import Decimal


item1_name = "Notebook"
item1_price = "4.99"
item1_qty = "2"

item2_name = "Pen Pack"
item2_price = "7.50"
item2_qty = "1"

item3_name = "Backpack"
item3_price = "34.99"
item3_qty = "1"

tax_rate = "0.075"  # 7.5% sales tax

# Convert prices and the tax rate to Decimal for exact base-10 arithmetic.
price1 = Decimal(item1_price)
price2 = Decimal(item2_price)
price3 = Decimal(item3_price)
rate = Decimal(tax_rate)

# Convert quantities to int because they count whole items.
qty1 = int(item1_qty)
qty2 = int(item2_qty)
qty3 = int(item3_qty)

line1 = price1 * qty1
line2 = price2 * qty2
line3 = price3 * qty3
subtotal = line1 + line2 + line3
tax = (subtotal * rate).quantize(Decimal("0.01"))
total = subtotal + tax

width = 40
border = "=" * width

print(border)
print(f"{'STORE RECEIPT':^{width}}")
print(border)
for name, price, qty, line_total in (
    (item1_name, price1, qty1, line1),
    (item2_name, price2, qty2, line2),
    (item3_name, price3, qty3, line3),
):
    unit_price = f"${price:.2f} x {qty}"
    amount = f"${line_total:.2f}"
    print(f"{name:<16}{unit_price:<14}{amount:>10}")

print("-" * width)
tax_label = f"Tax ({rate:.1%}):"
print(f"{'Subtotal:':<30}{f'${subtotal:.2f}':>10}")
print(f"{tax_label:<30}{f'${tax:.2f}':>10}")
print(border)
print(f"{'TOTAL:':<30}{f'${total:.2f}':>10}")
print(border)
