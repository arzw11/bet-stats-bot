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
from uuid import (
    UUID,
    uuid4,
)

from domain.exceptions.base import (
    NegativeValueException,
    NotAnIntegerException,
    OIDValueException,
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
class OID(BaseValueObject):
    value: str

    def validate(self):
        try:
            UUID(self.value)
        except ValueError:
            raise OIDValueException(value=self.value)

    def as_generic_type(self) -> str:
        return str(self.value)

    @classmethod
    def create(cls) -> "OID":
        return OID(str(uuid4()))

    def __str__(self):
        return self.value

    def __eq__(self, other):
        return isinstance(other, OID) and self.value == other.value

    def __hash__(self):
        return hash(self.value)

    def __lt__(self, other):
        if isinstance(other, OID):
            return self.value < other.value
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, OID):
            return self.value <= other.value
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, OID):
            return self.value > other.value
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, OID):
            return self.value >= other.value
        return NotImplemented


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


@dataclass(frozen=True)
class Float(BaseValueObject):
    value: float

    def validate(self):
        ...

    def as_generic_type(self) -> float:
        return float(self.value)


@dataclass(frozen=True)
class IntegerWOL(BaseValueObject):
    value: int

    def validate(self):
        if not isinstance(self.value, int):
            raise NotAnIntegerException(value=self.value)

    def as_generic_type(self) -> int:
        return int(self.value)
