from fastapi import FastAPI, HTTPException
from typing import Dict, Any
from cart import add_to_cart, cart_checkout, get_all_products

app = FastAPI()


@app.get("/products/", response_model=Dict[str, Any])
def show_products() -> Dict[str, Any]:
    """
    Retrieve all available products.

    Returns:
        A dictionary with a list of product dictionaries.
    """
    products = get_all_products()
    return {"Products": products}


@app.post("/cart/add", response_model=Dict[str, Any])
def add_to_cart_endpoint(product_id: int, qty: int) -> Dict[str, Any]:
    """
    Add a product to the cart or increase its quantity.

    Query Parameters:
        product_id (int): The ID of the product to add.
        qty (int): The quantity of the product to add.

    Returns:
        A success message and the updated cart item.

    Raises:
        HTTPException: If quantity is invalid or product is not found.
    """
    # Ensure quantity is positive
    if qty <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be positive")

    try:
        # Add product to cart
        cart_item = add_to_cart(product_id, qty)
        return {
            "message": "Product added to cart successfully",
            "cart_item": cart_item
        }
    except ValueError as e:
        # Handle invalid product ID
        raise HTTPException(status_code=404, detail=str(e))


@app.get("/cart/checkout", response_model=Dict[str, Any])
def checkout_endpoint() -> Dict[str, Any]:
    """
    Get a summary of the current cart including total cost.

    Returns:
        A dictionary with the cart items and total bill.
    """
    checkout = cart_checkout()
    return {"Bill": checkout}
