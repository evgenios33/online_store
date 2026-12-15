from src.base_category import BaseCategory
from src.products import Product


class Order(BaseCategory):
    product: "Product"
    quantity: int
    total_price: float

    def __init__(self, product, quantity):
        if not isinstance(product, Product):
            raise TypeError("В заказе может быть только один объект класса Product")
        if quantity <= 0:
            raise ValueError("Количество товара должно быть больше нуля")

        super().__init__(name=product.name, description=product.description)
        self.product = product
        self.quantity = quantity
        self.total_price = product.price * quantity

    def __str__(self) -> str:
        return (
            f"{self.name}\nКоличество: {self.quantity} шт.\n"
            f"Итоговая стоимость: {self.total_price} руб."
        )
