from dataclasses import dataclass

from domain.exceptions.base import ApplicationException


@dataclass(eq=False)
class UserExistException(ApplicationException):
    text: str

    @property
    def message(self) -> str:
        return f"User {self.text} already exists."


@dataclass(eq=False)
class UserNotFoundException(ApplicationException):
    text: str

    @property
    def message(self) -> str:
        return f"User {self.text} not found."
