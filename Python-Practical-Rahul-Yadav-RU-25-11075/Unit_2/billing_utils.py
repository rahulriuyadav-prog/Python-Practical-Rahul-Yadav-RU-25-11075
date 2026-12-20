# Name: Rahul Yadav
# Roll Number: RU-25-11075
# Unit: 2
# Question: 2.1 (helper module)

"""billing_utils.py - helper functions for the retail billing system"""

GST_RATE = 0.18


def tiered_discount(subtotal):
    """Return discount rate based on subtotal."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def add_to_cart(inventory, cart, code, qty):
    """Add item to cart if available. Returns (ok, message)."""
    if code not in inventory:
        return False, f"Item code '{code}' not found."
    if qty <= 0:
        return False, "Quantity must be positive."
    if inventory[code]["stock"] < qty:
        return False, f"Only {inventory[code]['stock']} in stock."
    inventory[code]["stock"] -= qty
    cart.append({"code": code, "qty": qty})
    return True, f"Added {qty} x {inventory[code]['name']}."


def cart_subtotal(inventory, cart):
    return sum(inventory[i["code"]]["price"] * i["qty"] for i in cart)
