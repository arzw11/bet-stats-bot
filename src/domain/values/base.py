from abc import (
    ABC,
    abstractmethod,
)
from dataclasses import dataclass
from typing import (
    Any,
    Generic,
    TypeVar,
)

from domain.exceptions.base import (
    NegativeValueException,
    NotAnIntegerException,
)


VT = TypeVar('VT', bound=Any)


@dataclass(frozen=True)
class BaseValueObject(ABC, Generic[VT]):
    value: VT

    def __post_init__(self):
        self.validate()

    @abstractmethod
    def validate(self):
        ...

    @abstractmethod
    def as_generic_type(self) -> VT:
        ...


@dataclass(frozen=True)
class Integer(BaseValueObject):
    value: int

    def validate(self):
        if not isinstance(self.value, int):
            raise NotAnIntegerException(value=self.value)

        if self.value < 0:
            raise NegativeValueException(value=self.value)

    def as_generic_type(self) -> int:
        return int(self.value)
