import csv
from collections import defaultdict

INPUT_FILE = "sales_data.csv"
REPORT_FILE = "sales_report.txt"
SUMMARY_FILE = "product_summary.csv"

total_revenue = 0.0
product_revenue = defaultdict(float)
product_quantity = defaultdict(int)
daily_revenue = defaultdict(float)

# Read and process sales data
with open(INPUT_FILE, "r", newline="") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        date = row["date"]
        product = row["product"]
        quantity = int(row["quantity"])
        price = float(row["price"])

        revenue = quantity * price

        total_revenue += revenue
        product_revenue[product] += revenue
        product_quantity[product] += quantity
        daily_revenue[date] += revenue

# Find day with highest revenue
best_day = max(daily_revenue, key=daily_revenue.get)
best_day_revenue = daily_revenue[best_day]

# Write text report
with open(REPORT_FILE, "w") as report:
    report.write("SALES REPORT\n")
    report.write("=" * 40 + "\n\n")

    report.write(f"Total Revenue: ${total_revenue:.2f}\n\n")

    report.write("Revenue by Product:\n")
    for product, revenue in sorted(product_revenue.items()):
        report.write(f"  {product}: ${revenue:.2f}\n")

    report.write("\nQuantity Sold by Product:\n")
    for product, quantity in sorted(product_quantity.items()):
        report.write(f"  {product}: {quantity}\n")

    report.write(
        f"\nHighest Revenue Day: {best_day} "
        f"(${best_day_revenue:.2f})\n"
    )

# Write summary CSV
with open(SUMMARY_FILE, "w", newline="") as summary_file:
    fieldnames = ["product", "total_quantity", "total_revenue"]

    writer = csv.DictWriter(summary_file, fieldnames=fieldnames)
    writer.writeheader()

    for product in sorted(product_quantity):
        writer.writerow({
            "product": product,
            "total_quantity": product_quantity[product],
            "total_revenue": f"{product_revenue[product]:.2f}"
        })

print("Analysis complete.")
print(f"Report written to {REPORT_FILE}")
print(f"Product summary written to {SUMMARY_FILE}")