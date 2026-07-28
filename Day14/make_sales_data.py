import csv
import random
from datetime import datetime, timedelta

random.seed(42)

salepeople = ["Maya Patel", "Alex Rivera", "Priya Shah", "Jordan Lee", "Sam Chen", "Riley Kim"]

products = [
    ("Widget Pro", "Hardware", 129.99),
    ("Widget Lite", "Hardware", 49.99),
    ("Gadget X", "Hardware", 199.99),
    ("CloudSync", "Software", 29.99),
    ("DataShield", "Software", 89.99),
    ("ProAssist", "Services", 499.99),
    ("SupportPlus", "Services", 199.99),
]

#Generate ~80 rows of sales for the past week
start_date = datetime(2026, 4, 13)
rows = []

for i in range(80):
    day_offset = random.randint(0, 6)
    date = start_date+timedelta(days=day_offset)
    product_name, category, unit_price = random.choice(products)
    quantity = random.randint(1,5)
    rows.append({
        "date": date.strftime("%Y-%m-%d"),
        "salesperson": random.choice(salepeople),
        "product": product_name,
        "category": category,
        "quantity": quantity,
        "revenue": round(unit_price * quantity, 2)
    })

#manual rows -messy - missing data
rows.append({
    "date": "2026-04-14",
    "salesperson": " Maya Patel ",
    "product": "Widget Pro",
    "category": "Hardware",
    "quantity": 2,
    "revenue": 259.98
})

rows.append({
    "date": "",
    "salesperson": "Alex Rivera",
    "product": "CloudSync",
    "category": "Software",
    "quantity": 1,
    "revenue": 29.99
})
rows.append({
    "date": "2026-04-17",
    "salesperson": "",
    "product": "DataShield",
    "category": "Software",
    "quantity": 3,
    "revenue": 269.97
})

with open("sales_raw.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
print(f"Wrote {len(rows)} rows to sales_raw.csv.")