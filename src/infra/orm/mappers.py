from typing import Optional

from sqlalchemy.engine.interfaces import Dialect
from sqlalchemy.types import (
    BigInteger,
    Integer as IntegerSQL,
    Numeric,
    String as StringSQL,
    TypeDecorator,
)

from domain.values.base import (
    Integer as IntegerVO,
    OID,
)
from domain.values.bet import Ratio
from domain.values.event import Title
from domain.values.user import (
    TelegramID,
    Username,
)


class OIDType(TypeDecorator):
    impl = StringSQL(length=36)
    cache_ok = True

    def process_bind_param(self, value: Optional[OID], dialect: Dialect) -> Optional[str]:
        if value:
            return value.as_generic_type()

        return None

    def process_result_value(self, value: Optional[OID], dialect: Dialect) -> Optional[OID]:
        if value:
            return OID(value)

        return None


class TelegramIDType(TypeDecorator):
    impl = BigInteger()
    cache_ok = True

    def process_bind_param(self, value: Optional[TelegramID], dialect: Dialect) -> Optional[int]:
        if value:
            return value.as_generic_type()

        return None

    def process_result_value(self, value: Optional[int], dialect: Dialect) -> Optional[TelegramID]:
        if value:
            return TelegramID(value)

        return None


class UsernameType(TypeDecorator):
    impl = StringSQL()
    cache_ok = True

    def process_bind_param(self, value: Optional[Username], dialect: Dialect) -> Optional[str]:
        if value:
            return value.as_generic_type()

        return None

    def process_result_value(self, value: Optional[str], dialect: Dialect) -> Optional[Username]:
        if value:
            return Username(value)

        return None


class TitleType(TypeDecorator):
    impl = StringSQL(length=64)
    cache_ok = True

    def process_bind_param(self, value: Optional[Title], dialect: Dialect) -> Optional[str]:
        if value:
            return value.as_generic_type()

        return None

    def process_result_value(self, value: Optional[str], dialect: Dialect) -> Optional[Title]:
        if value:
            return Title(value)

        return None


class IntegerType(TypeDecorator):
    impl = IntegerSQL()
    cache_ok = True

    def process_bind_param(self, value: Optional[IntegerVO], dialect: Dialect) -> Optional[int]:
        if value:
            return value.as_generic_type()

        return None

    def process_result_value(self, value: Optional[int], dialect: Dialect) -> Optional[IntegerVO]:
        if value:
            return IntegerVO(value)

        return None


class RatioType(TypeDecorator):
    impl = Numeric(10, 2)
    cache_ok = True

    def process_bind_param(self, value: Optional[Ratio], dialect: Dialect) -> Optional[float]:
        if value:
            return value.as_generic_type()

        return None

    def process_result_value(self, value: Optional[float], dialect: Dialect) -> Optional[Ratio]:
        if value:
            return Ratio(float(value))
