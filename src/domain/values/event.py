from dataclasses import dataclass

from domain.exceptions.base import EmptyTextException
from domain.exceptions.event import TitleTooLongException
from domain.values.base import BaseValueObject


@dataclass(frozen=True)
class Title(BaseValueObject):
    value: str

    def validate(self):
        if not self.value:
            raise EmptyTextException()

        if len(self.value) > 65:
            raise TitleTooLongException(text=self.value)

    def as_generic_type(self) -> str:
        return str(self.value)
