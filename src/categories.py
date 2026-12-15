from .base_category import BaseCategory
from .exceptions import ZeroQuantityError
from .products import Product


class Category(BaseCategory):
    category_count = 0
    product_count = 0

    def __init__(self, name, description, products: list[Product] | None = None):
        super().__init__(name, description)
        self.__products: list[Product] = products or []
        Category.category_count += 1
        Category.product_count += len(self.__products) if products else 0

    def __str__(self):
        product_count = 0
        for products in self.__products:
            product_count += products.quantity
        return f"{self.name}, количество продуктов: {product_count} шт.\n"

    def add_product(self, product: Product) -> None:
        if isinstance(product, Product):
            try:
                if product.quantity == 0:
                    raise ZeroQuantityError(
                        "Нельзя добавить товар с нулевым количеством."
                    )
            except ZeroQuantityError as e:
                print(str(e))
            else:
                self.__products.append(product)
                Category.product_count += 1
                print("Товар успешно добавлен.")
            finally:
                print("Обработка добавления товара завершена.")
        else:
            raise TypeError

    @property
    def list_products(self) -> list[Product]:
        return self.__products

    @property
    def products(self) -> str:
        product_str = ""
        for product in self.__products:
            product_str += f"{str(product)}\n"
        return product_str

    def middle_price(self):
        try:
            return round(
                sum([product.price for product in self.__products])
                / len(self.__products),
                2,
            )
        except ZeroDivisionError:
            return 0
