from datetime import datetime
from typing import Annotated

from sqlalchemy import DateTime
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
)

import pytz

from domain.values.base import OID
from infra.orm.mappers import OIDType


oid = Annotated[
    OID,
    mapped_column(
        OIDType,
        primary_key=True,
        default=OID.create,
    ),
]
created_at = Annotated[
    datetime,
    mapped_column(
        default=lambda: datetime.now(tz=pytz.timezone("Europe/Moscow")),
        nullable=False,
        type_=DateTime(timezone=True),
    ),
]
updated_at = Annotated[
    datetime,
    mapped_column(
        default=lambda: datetime.now(tz=pytz.timezone("Europe/Moscow")),
        onupdate=lambda: datetime.now(tz=pytz.timezone("Europe/Moscow")),
        nullable=False,
        type_=DateTime(timezone=True),
    ),
]


class Base(DeclarativeBase):
    ...


class TimedBaseModel(Base):
    __abstract__ = True

    id: Mapped[oid] # noqa
    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]
