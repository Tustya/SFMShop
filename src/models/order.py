from models.product import Product
from models.user import User
from models.exceptions import ValidationError, BusinessLogicError


class Order:
    def __init__(self, user: User, products: list[Product] | None = None):
        self.user = user
        product_list = list(products) if products is not None else []
        if len(product_list) == 0:
            raise BusinessLogicError(
                "Заказ не может содержать пустой список товаров"
            )
        self.products = product_list

    def calculate_total(self) -> float:
        return sum(product.price * product.quantity for product in self.products)

    def __lt__(self, other):
        if not isinstance(other, Order):
            return NotImplemented
        return self.calculate_total() < other.calculate_total()

    def __eq__(self, other):
        if not isinstance(other, Order):
            return NotImplemented
        return self.user == other.user and self.products == other.products

    def __str__(self):
        return (
            f"Заказ пользователя {self.user.name} на сумму {self.calculate_total()} руб."
        )

    def __repr__(self) -> str:
        return f"Order({self.user!r}, {self.products!r})"

    def add_product(self, product: Product):
        if not isinstance(product, Product):
            raise ValidationError("Товар должен быть экземпляром класса Product")

        self.products.append(product)
