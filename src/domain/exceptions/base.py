from dataclasses import dataclass
from typing import Any


@dataclass(eq=False)
class ApplicationException(Exception):
    @property
    def message(self):
        return "An application error has occurred."


@dataclass(eq=False)
class OIDValueException(ApplicationException):
    value: str

    @property
    def message(self) -> str:
        return f"Invalid OID: {self.value}"


@dataclass(eq=False)
class EmptyTextException(ApplicationException):
    @property
    def message(self) -> str:
        return "The text cannot be empty."


@dataclass(eq=False)
class NotAnIntegerException(ApplicationException):
    value: Any

    @property
    def message(self) -> str:
        return f"Value must be an integer, got {type(self.value).__name__}: {self.value}"


@dataclass(eq=False)
class NegativeValueException(ApplicationException):
    value: int

    @property
    def message(self) -> str:
        return f"Value must be non-negative, got {self.value}"


@dataclass(eq=False)
class FloatExpectedException(ApplicationException):
    value: Any

    @property
    def message(self) -> str:
        return f"Value must be an float, got {type(self.value).__name__}: {self.value}"
