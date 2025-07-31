from typing import Dict, Union

class Product:
    """
    Represents a product with an ID, name, and price.
    """
    def __init__(self, id: int, name: str, price: float) -> None:
        """
        Initialize a Product instance.

        Args:
            id: Unique identifier for the product.
            name: Name of the product.
            price: Price of the product.

        Raises:
            ValueError: If id is negative, name is empty, or price is negative.
        """
        if id < 0:
            raise ValueError("Product ID cannot be negative")
        if not name.strip():
            raise ValueError("Product name cannot be empty")
        if price < 0:
            raise ValueError("Product price cannot be negative")

        self.id: int = id
        self.name: str = name
        self.price: float = price

    def to_dict(self) -> Dict[str, Union[int, str, float]]:
        """
        Convert the Product instance to a dictionary.

        Returns:
            Dictionary containing product details (id, name, price).
        """
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price
        }