# Name: Rahul Yadav
# Roll Number: RU-25-11075
# Unit: 2
# Question: 2.1

"""Modular Retail Inventory & Billing System (driver script)"""
import math
from datetime import datetime

import billing_utils as bu

inventory = {
    "P101": {"name": "Rice 5kg", "price": 320.0, "stock": 20, "category": "Grocery"},
    "P102": {"name": "Headphones", "price": 1499.0, "stock": 10, "category": "Electronics"},
    "P103": {"name": "Notebook", "price": 60.0, "stock": 100, "category": "Stationery"},
    "P104": {"name": "Pen Pack", "price": 120.0, "stock": 50, "category": "Stationery"},
    "P105": {"name": "Phone Charger", "price": 799.0, "stock": 15, "category": "Electronics"},
}
promo_categories = {"Stationery", "Clothing", "Toys"}


def show_inventory():
    print(f"\n{'Code':<6}{'Name':<16}{'Price':>8}{'Stock':>7}  Category")
    for code, d in inventory.items():
        print(f"{code:<6}{d['name']:<16}{d['price']:>8.2f}{d['stock']:>7}  {d['category']}")


def print_invoice(cart):
    subtotal = bu.cart_subtotal(inventory, cart)
    rate = bu.tiered_discount(subtotal)
    discount = subtotal * rate
    taxable = subtotal - discount
    gst = taxable * bu.GST_RATE
    total = math.ceil(taxable + gst)  # round up to whole rupee

    purchased = {inventory[i["code"]]["category"] for i in cart}  # set of unique categories
    promo_hit = purchased & promo_categories
    other = purchased - promo_categories

    print("\n" + "=" * 52)
    print("                 RETAIL INVOICE")
    print("Date/Time:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 52)
    print(f"{'Item':<18}{'Qty':>5}{'Price':>10}{'Amount':>12}")
    for i in cart:
        d = inventory[i["code"]]
        print(f"{d['name']:<18}{i['qty']:>5}{d['price']:>10.2f}{d['price'] * i['qty']:>12.2f}")
    print("-" * 52)
    print(f"{'Subtotal':<33}{subtotal:>19.2f}")
    print(f"{f'Discount ({rate:.0%})':<33}{(-discount if discount else 0.0):>19.2f}")
    print(f"{f'GST ({bu.GST_RATE:.0%})':<33}{gst:>19.2f}")
    print(f"{'GRAND TOTAL':<33}{total:>19.2f}")
    print("-" * 52)
    print("Categories purchased:", ", ".join(sorted(purchased)))
    print("Promotional categories bought:", ", ".join(sorted(promo_hit)) or "None")
    print("Non-promotional categories:", ", ".join(sorted(other)) or "None")


def main():
    cart = []
    while True:
        print("\n1. Show inventory  2. Add to cart  3. Checkout  0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            show_inventory()
        elif ch == "2":
            code = input("Item code: ").strip().upper()
            try:
                qty = int(input("Quantity: "))
            except ValueError:
                print("Invalid quantity.")
                continue
            print(bu.add_to_cart(inventory, cart, code, qty)[1])
        elif ch == "3":
            if not cart:
                print("Cart is empty.")
            else:
                print_invoice(cart)
                break
        elif ch == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
