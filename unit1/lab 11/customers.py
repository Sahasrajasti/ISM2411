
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

print("--- Exercise 3 ----")

