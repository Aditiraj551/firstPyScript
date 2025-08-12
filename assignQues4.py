# Data for the receipt
items = [
    ("Apples", 2, 50.00),
    ("Milk", 1, 45.50),
    ("Bread", 3, 30.00)
]

# Calculate total
total = sum(qty * price for _, qty, price in items)

# Print header
print("{:<10} {:>5} {:>10} {:>10}".format("Item", "Qty", "Unit Price", "Total"))
print("-" * 40)

# Print each item
for name, qty, price in items:
    print("{:<10} {:>5} {:>10.2f} {:>10.2f}".format(name, qty, price, qty * price))

print("-" * 40)
# Print total
print("{:<10} {:>5} {:>10} {:>10.2f}".format("TOTAL", "", "", total))
