# In the real world, I would use the command .get() when I am not sure if there is a key that exists in the dictionary as it would allow me to prevent errors and I can set a default value. Bracket notation would be used when I know the key exists and need to access the value directly. My rule of thumb would be to use .get() to be on the safe side and the brackets for when I am aware the key is there.
# This is because both organize data and summarize the information. Python would be more usegul because it can process the data faster and update the summaries without changing the tables.
print("--- Exercise 1 ----")

customer = {
    "name": "Alice",
    "email": "alice@example.com",
    "tier": "gold",
    "ytd_spend": 12400.00
}

print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])

print("--- Exercise 2 ----")

customer["phone"] = "555-5555"
print(customer)
customer["tier"] = "platinum"
del customer ["name"]
print(customer)

print(customer.get("Name", "Not Found"))

print("--- Exercise 3 ----")

print(customer.get("email", "no email on file"))

print("--- Exercise 4 ----")

for key, value in customer.items():
    print(f"{key}: {value}")

for something in customer:
    print(something)

print("--- Exercise 5 ----")

tier_discounts = {
    "bronze": 0.00,
    "silver": 0.05,
    "gold":   0.10,
    "platinum": 0.15,
}
purchase = 200
discount_rate = tier_discounts.get(customer["tier"], 0)
final_price = purchase * (1-discount_rate)
print(f"Tier: {customer["tier"]}")
print(f"Discount Rate: {discount_rate * 100}%")
print(f"Final Price: ${final_price:.2f}")

print("--- Exercise 6 ----")

customers = [
    {"name": "Bob", "tier": "silver", "ytd_spend": 3200},
    {"name": "Carol", "tier": "gold", "ytd_spend": 8750},
    {"name": "David", "tier": "bronze", "ytd_spend": 450},

]

for record in customers:
    rate = tier_discounts.get(record["tier"], 0)
    discount = 300 * rate
    print(f"{record["name"]} ({record["tier"]}) ${discount:.2f} off a $300 purchase")

print("--- Exercise 7 ----")

catalog = {
"Widget A": {"price": 9.99,  "stock": 150},
"Gadget C": {"price": 49.99, "stock": 8},
}
for name, details in catalog.items():
    if details["stock"] < 20:
        print(f"LOW STOCK: {name} — only {details['stock']} left")


print("--- Exercise 8 ----")

transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200},
]

sales_by_region = {}
for sale in transactions:
    region = sale["region"]
    amount = sale["amount"]
    sales_by_region[region] = sales_by_region.get(region, 0) +amount

print(sales_by_region)

for region in sorted(sales_by_region):
    print(f"{region}: ${sales_by_region[region]:.2f}")







