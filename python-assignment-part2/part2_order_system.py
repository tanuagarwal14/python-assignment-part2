# Restaurant Order Management System

#Given Data
menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

# Task 1 - Explore the Menu
#Grouping the menu by category
categories = ["Starters","Mains","Desserts"]
for cat in categories:
    print("\n=====",cat,"=====")
    for item in menu:
        if menu[item]["category"]==cat:
            if menu[item]["available"]==True:
                status="Available"
            else:
                status="Unavailable"
            print(f"{item:<18} ₹{menu[item]['price']:.2f}   [{status}]")

# total items on the menu
print("\nTotal number of items on the menu:",len(menu))

# total available items
available_count=0
for item in menu:
    if menu[item]["available"]==True:
        available_count+=1
print("Total number of available items:",available_count)

# the most expensive item
max_item=""
max_price=0
for item in menu:
    if menu[item]["price"]>max_price:
        max_price=menu[item]["price"]
        max_item=item
print("Most expensive item:",max_item,"- ₹"+str(max_price))

# items under 150
print("\nItems priced under ₹150:")
for item in menu:
    if menu[item]["price"]<150:
        print(item,"- ₹"+str(menu[item]["price"]))


# Task 2 - Cart Operations

cart = []

# Show the cart items
def show_cart():
    if len(cart) == 0:
        print("\nYour cart is empty.")
    else:
        print("\nItems in your cart:")
        for entry in cart:
            print(f"\n{entry['item']} × {entry['quantity']}    ₹{entry['price'] * entry['quantity']:.2f}")

# Add item to the cart
def add_to_cart(item_name, quantity):

    # check if item exists in menu
    if item_name not in menu:
        print(f"\n{item_name} does not exist in the menu.")
        return

    # check if item is available
    if menu[item_name]["available"] == False:
        print(f"\n{item_name} is currently unavailable.")
        return

    found = False  

    # check if item already in cart
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] += quantity
            print(f"\nUpdated quantity of {item_name} to {entry['quantity']}.")
            found = True
            break

    # if item not in cart, add new
    if not found:
        cart.append({
            "item": item_name,
            "quantity": quantity,
            "price": menu[item_name]["price"]
        })
        print(f"\n{item_name} added to your cart.")

# Remove item from the cart
def remove_from_cart(item_name):
    for entry in cart:
        if entry["item"] == item_name:
            cart.remove(entry)
            print(f"\n{item_name} removed from your cart.")
            return
    print(f"\n{item_name} is not in your cart.")

# Update item quantity 
def update_quantity(item_name, quantity):
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] = quantity
            print(f"\nUpdated {item_name} quantity to {quantity}.")
            return
    print(f"\n{item_name} is not in your cart.")

# Order summary (Subtotal, GST, Total)
def order_summary():
    print("\n========== Order Summary ==========")
    subtotal = 0
    for entry in cart:
        item_total = entry["price"] * entry["quantity"]
        subtotal += item_total
        print(f"{entry['item']} × {entry['quantity']}    ₹{item_total:.2f}")

    gst = subtotal * 0.05
    total = subtotal + gst

    print("------------------------------------")
    print(f"Subtotal: ₹{subtotal:.2f}")
    print(f"GST (5%): ₹{gst:.2f}")
    print(f"Total Payable: ₹{total:.2f}")
    print("====================================")

# Simulation
add_to_cart("Paneer Tikka", 2)    
add_to_cart("Gulab Jamun", 1)     
add_to_cart("Paneer Tikka", 1)    # should become 3
add_to_cart("Mystery Burger", 1)  # does not exist
add_to_cart("Chicken Wings", 1)   # unavailable

show_cart()

remove_from_cart("Gulab Jamun")

show_cart()

# FINAL ORDER SUMMARY
order_summary()


# Task 3 - Inventory Tracker with Deep Copy

import copy  # Importing copy for deep copy functionality

# Deep copy of the inventory
inventory_backup = copy.deepcopy(inventory)

#Changing stock in inventory
inventory["Paneer Tikka"]["stock"] = 2
print("Inventory after change:",inventory["Paneer Tikka"]["stock"]) 
print("Inventory Backup:",inventory_backup["Paneer Tikka"]["stock"])

# Restore inventory to original state from the backup
inventory = copy.deepcopy(inventory_backup)

# Using the cart from Task 2 
# Deducting quantities from inventory
for entry in cart:
    item = entry["item"]
    quantity = entry["quantity"]

    if item in inventory:
        # Checking if stock is sufficient
        if inventory[item]["stock"] >= quantity:
            inventory[item]["stock"] -= quantity
            print(f"Order fulfilled: {item} x{quantity}")
        else:
            print(f"Warning: Insufficient stock for {item}. Only {inventory[item]['stock']} left.")
            inventory[item]["stock"] = 0  # Deduct what is available
    else:
        print(f"\n{item} is not available in inventory.")

# Reorder alerts for items at or below reorder level
for item in inventory:
    if inventory[item]["stock"] <= inventory[item]["reorder_level"]:
        print(f"⚠ Reorder Alert: {item} — Only {inventory[item]['stock']} unit(s) left (reorder level: {inventory[item]['reorder_level']})")

# Print final inventory and inventory_backup to confirm they differ
print("\nFinal Inventory:")
print(inventory)

print("\nInventory Backup:")
print(inventory_backup)


# Task 4 - Daily Sales Log Analysis

# Total revenue per day
print("\nTotal Revenue per Day:")
daily_revenue = {}
for date, orders in sales_log.items():
    total = sum(order["total"] for order in orders)
    daily_revenue[date] = total
    print(f"{date}: ₹{total:.2f}")

# Best-selling day (highest revenue)
best_day = max(daily_revenue, key=daily_revenue.get)
print("\nBest-Selling Day:")
print(f"{best_day}: ₹{daily_revenue[best_day]:.2f}")

# Most ordered item
item_count = {}
for orders in sales_log.values():
    for order in orders:
        for item in order["items"]:
            item_count[item] = item_count.get(item, 0) + 1

most_ordered_item = max(item_count, key=item_count.get)
print("\nMost Ordered Item:")
print(f"{most_ordered_item}: {item_count[most_ordered_item]} orders")

# Adding New Day
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
]

# Updated revenue
print("\nUpdated Revenue per Day:")
daily_revenue_updated = {}
for date, orders in sales_log.items():
    total = sum(order["total"] for order in orders)
    daily_revenue_updated[date] = total
    print(f"{date}: ₹{total:.2f}")

best_day_updated = max(daily_revenue_updated, key=daily_revenue_updated.get)
print("\nUpdated Best-Selling Day:")
print(f"{best_day_updated}: ₹{daily_revenue_updated[best_day_updated]:.2f}")

# Numbered list
print("\nAll Orders (Numbered):")
order_number = 1
for date, orders in sales_log.items():
    for order in orders:
        print(f"{order_number}.  [{date}] Order #{order['order_id']}  — ₹{order['total']:.2f} — Items: {', '.join(order['items'])}")
        order_number += 1