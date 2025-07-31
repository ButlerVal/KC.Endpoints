import json
import math
from typing import List

PRODUCT_FILE = "products.json"
CART_FILE = "cart_data.json"

def load_products():
    try:
        with open(PRODUCT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    
def get_all_products() -> List[dict]:
    products = load_products()
    return list(products)    

def load_cart():
    try:
        with open(CART_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_cart(cart):
    with open(CART_FILE, "w", encoding="utf-8") as f:
        json.dump(cart, f, indent=4)

def add_to_cart(product_id: int, quantity: int):
    products = load_products()
    cart = load_cart()
    product = next((p for p in products if p["id"] == product_id), None)

    if not product:
        raise ValueError("Product not found")

    pid_str = str(product_id)
    if pid_str in cart:
        cart[pid_str]["quantity"] += quantity
    else:
        cart[pid_str] = {
            "name": product["name"],
            "price": product["price"],
            "quantity": quantity
        }

    save_cart(cart)
    return cart[pid_str]

def checkout():
    cart = load_cart()
    if not cart:
        return {"message": "Cart is empty"}

    total = 0
    items = []
    for pid, item in cart.items():
        subtotal = item["price"] * item["quantity"]
        total += subtotal
        items.append({
            "product_id": pid,
            "name": item["name"],
            "quantity": item["quantity"],
            "subtotal": round(subtotal, 2)
        })

    return {
        "items": items,
        "total": round(total, 2)
    }
