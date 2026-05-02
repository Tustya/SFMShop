from models.exceptions import ValidationError


class Product:
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.quantity = quantity
        self.price = price

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise ValidationError("Цена не может быть отрицательной")
        self._price = value

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.price == other.price

    def __str__(self):
        return f"Товар: {self.name}, Цена: {self.price} руб., Количество: {self.quantity}"
    
    def __repr__(self) -> str:
        return f"Product({self.name!r}, {self.price}, {self.quantity})"
