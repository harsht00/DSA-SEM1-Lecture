# Basic 3: Food orders are prepared in arrival order
orders = ["Order-101", "Order-102", "Order-103"]
print("New orders:", orders)

while orders:
    print("Preparing", orders.pop(0))
