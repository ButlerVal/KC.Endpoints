from fastapi import FastAPI, HTTPException
from typing import Dict
from cart import add_to_cart, checkout, get_all_products

app = FastAPI()

@app.get("/products/")
def show_products():
    products = get_all_products()
    return {"Products": products}
