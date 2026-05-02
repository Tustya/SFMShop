from models.exceptions import ValidationError


class User:
    def __init__(self, name: str, email: str):
        self.name = name
        self._email = email

    @property
    def email(self) -> str:
        return self._email

    def set_email(self, email: str) -> None:
        if "@" not in email:
            raise ValidationError("Email должен содержать @")
        self._email = email

    def __eq__(self, other):
        if not isinstance(other, User):
            return NotImplemented
        return self.name == other.name and self._email == other._email

    def __str__(self) -> str:
        return f"Пользователь: {self.name}, Email: {self._email}"

    def __repr__(self) -> str:
        return f"User({self.name!r}, {self._email!r})"
