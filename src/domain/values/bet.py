from dataclasses import dataclass

from domain.exceptions.base import FloatExpectedException
from domain.exceptions.bet import RatioTooSmallException
from domain.values.base import BaseValueObject


@dataclass(frozen=True)
class Ratio(BaseValueObject):
    value: float

    def validate(self):
        if not isinstance(self.value, float):
            raise FloatExpectedException(value=self.value)

        if self.value < 1:
            raise RatioTooSmallException(value=self.value)

        if round(self.value, 2) != self.value:
            raise ValueError(f"Ratio must have at most 2 decimal places, got {self.value}")

    def as_generic_type(self) -> float:
        return round(self.value, 2)
