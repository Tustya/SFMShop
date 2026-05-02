from models.user import User
from models.product import Product
from models.order import Order
from models.payment import CardPayment, PayPalPayment
from models.exceptions import ValidationError


def process_order_system():
    user = User("Иван", "ivan@test.com")
    print(user)

    product1 = Product("Ноутбук", 50000, 2)
    product2 = Product("Мышь", 1500, 3)

    order = Order(user, [product1, product2])
    print(repr(order))

    total = order.calculate_total()
    print("Общая стоимость заказа:", total)

    payments = [
        CardPayment(1000, "1234 5678 9012 3456"),
        PayPalPayment(2000, "test@paypal.com"),
    ]
    for payment in payments:
        print(payment.process_payment())

    sorted_products = sorted([product1, product2])
    for product in sorted_products:
        print(product)

    try:
        product2.price = -1000
    except ValidationError as validation_error:
        print("Ошибка валидации:", validation_error)


if __name__ == "__main__":
    process_order_system()
