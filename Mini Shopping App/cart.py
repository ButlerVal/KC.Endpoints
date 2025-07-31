import json
import math
from typing import List, Dict, Any, Optional

PRODUCT_FILE = "products.json"
CART_FILE = "cart_data.json"


def load_products() -> List[Dict[str, Any]]:
    """
    Load all products from the JSON file.

    Returns:
        List of products as dictionaries.
    """
    try:
        with open(PRODUCT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def get_all_products() -> List[Dict[str, Any]]:
    """
    Return the list of all products.

    Returns:
        List of product dictionaries.
    """
    return load_products()


def load_cart() -> Dict[str, Dict[str, Any]]:
    """
    Load the current shopping cart from the JSON file.

    Returns:
        Dictionary of cart items with product_id as string keys.
    """
    try:
        with open(CART_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_cart(cart: Dict[str, Dict[str, Any]]) -> None:
    """
    Save the current cart to the JSON file.

    Args:
        cart: The cart dictionary to save.
    """
    with open(CART_FILE, "w", encoding="utf-8") as f:
        json.dump(cart, f, indent=4)


def add_to_cart(product_id: int, quantity: int) -> Dict[str, Any]:
    """
    Add a product to the cart or update its quantity.

    Args:
        product_id: The ID of the product to add.
        quantity: The number of items to add.

    Returns:
        The updated cart item dictionary.

    Raises:
        ValueError: If the product is not found.
    """
    products = load_products()
    cart = load_cart()

    # Find product by ID
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        raise ValueError("Product not found")

    pid_str = str(product_id)

    # Update quantity if item already in cart, else add it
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


def cart_checkout() -> Dict[str, Any]:
    """
    Calculate the cart summary including each item's subtotal and total cost.

    Returns:
        A dictionary containing:
        - List of cart items with quantity and subtotal
        - Total cost of all items in cart
    """
    cart = load_cart()
    if not cart:
        return {"message": "Cart is empty"}

    total: float = 0.0
    items: List[Dict[str, Any]] = []

    # Calculate subtotal for each item and total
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
