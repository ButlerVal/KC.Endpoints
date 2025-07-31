from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Union, Any
from cart import add_to_cart, cart_checkout, get_all_products

app = FastAPI()

class CartItem(BaseModel):
    """
    Pydantic model for cart item input validation.
    """
    product_id: int
    qty: int

@app.get("/products/", response_model=Dict[str, List[Dict[str, Union[int, str, float]]]])
def show_products() -> Dict[str, List[Dict[str, Union[int, str, float]]]]:
    """
    Retrieve all available products.

    Returns:
        Dictionary containing a list of all products.
    """
    products = get_all_products()
    return {"Products": products}

@app.post("/cart/add", response_model=Dict[str, Union[str, Dict[str, Union[str, float, int]]]])
def add_to_cart_endpoint(item: CartItem) -> Dict[str, Union[str, Dict[str, Union[str, float, int]]]]:
    """
    Add a product to the cart or update its quantity.

    Args:
        item: CartItem containing product_id and quantity.

    Returns:
        Dictionary with success message and updated cart item.

    Raises:
        HTTPException: If product_id is not found or quantity is invalid.
    """
    if item.qty <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be positive")
    
    try:
        cart_item = add_to_cart(item.product_id, item.qty)
        return {"message": "Product added to cart successfully", "cart_item": cart_item}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.get("/cart/checkout", response_model=Dict[str, Union[str, List[Dict[str, Union[str, float, int]]]]])
def checkout_endpoint() -> Dict[str, Any]:
    """
    Calculate and return cart checkout details.

    Returns:
        Dictionary containing checkout details with items and total amount.
    """
    try:
        checkout = cart_checkout()
        return {"Bill": checkout}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))