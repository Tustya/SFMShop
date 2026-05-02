class Payment:
    def __init__(self, amount: float):
        self.amount = amount

    def process_payment(self) -> str:
        pass


class CardPayment(Payment):
    def __init__(self, amount: float, card_number: str):
        super().__init__(amount)
        self.__card_number = card_number

    def process_payment(self):
        return f"Оплата картой {self.__card_number[-4:]}: {self.amount} руб."



class PayPalPayment(Payment):
    def __init__(self, amount: float, email: str):
        super().__init__(amount)
        self.email = email

    def process_payment(self):
        return f"Оплата PayPal: {self.email}: {self.amount} руб."

