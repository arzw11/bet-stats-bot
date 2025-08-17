from dataclasses import dataclass

from domain.exceptions.base import ApplicationException


@dataclass(eq=False)
class RatioTooSmallException(ApplicationException):
    value: float

    @property
    def message(self) -> str:
        return f"Ratio must be 1 or greater, but got {self.value}"
