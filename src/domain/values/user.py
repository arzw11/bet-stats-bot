from dataclasses import dataclass

from domain.values.base import BaseValueObject


@dataclass(frozen=True)
class Username(BaseValueObject):
    value: str

    def validate(self):
        ...

    def as_generic_type(self) -> str:
        return str(self.value)


@dataclass(frozen=True)
class TelegramID(BaseValueObject):
    value: int

    def validate(self):
        ...

    def as_generic_type(self) -> int:
        return int(self.value)
