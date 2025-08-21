from dataclasses import dataclass

from domain.exceptions.base import ApplicationException


@dataclass(eq=False)
class RatioTooSmallException(ApplicationException):
    value: float

    @property
    def message(self) -> str:
        return f"Ratio must be 1 or greater, but got {self.value}"


@dataclass(eq=False)
class BetExistException(ApplicationException):
    text: str

    @property
    def message(self) -> str:
        return f"Bet {self.text} already exist."


@dataclass(eq=False)
class BetNotFoundException(ApplicationException):
    text: str

    @property
    def message(self) -> str:
        return f"Bet {self.text} not found."
