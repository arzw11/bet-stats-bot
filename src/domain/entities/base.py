from abc import ABC
from dataclasses import (
    dataclass,
    field,
)
from datetime import datetime

import pytz

from domain.values.base import OID


@dataclass(eq=False)
class BaseEntity(ABC):
    oid: OID = field(
        default_factory=OID.create,
        kw_only=True,
    )
    created_at: datetime = field(
        default_factory=lambda: datetime.now(tz=pytz.timezone("Europe/Moscow")),
        kw_only=True,
    )
    updated_at: datetime = field(
        default_factory=lambda: datetime.now(tz=pytz.timezone("Europe/Moscow")),
        kw_only=True,
    )

    def __hash__(self) -> int:
        return hash(self.oid.as_generic_type())

    def __eq__(self, __value: "BaseEntity") -> bool:
        return self.oid.as_generic_type() == __value.oid.as_generic_type()
