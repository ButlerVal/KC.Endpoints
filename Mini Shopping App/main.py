from fastapi import FastAPI, HTTPException
from typing import Dict
from cart import add_to_cart, cart_checkout, get_all_products

app = FastAPI()

@app.get("/products/")
def show_products():
    products = get_all_products()
    return {"Products": products}

@app.post("/cart/add", response_model=dict)
def add_to_cart_endpoint(product_id: int, qty: int):
    """Add a product to the cart or update its quantity.
    
    Args:
        product_id: ID of the product to add (query parameter).
        qty: Quantity to add (query parameter).
    
    Returns:
        Dict with success message and updated cart item.
    
    Raises:
        HTTPException: If product_id is not found or qty is invalid.
    """
    if qty <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be positive")
    
    try:
        cart_item = add_to_cart(product_id, qty)
        return {"message": "Product added to cart successfully", "cart_item": cart_item}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    
@app.get("/cart/checkout")
def checkout_endpoint():
    checkout = cart_checkout()
    return {"Bill": checkout}    

