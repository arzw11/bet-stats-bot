from sqlalchemy import (
    Enum,
    ForeignKey,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from domain.entities.bet import Outcome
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
from infra.orm.base import TimedBaseModel
from infra.orm.mappers import (
    IntegerType,
    RatioType,
    TelegramIDType,
    TitleType,
    UsernameType,
)


class User(TimedBaseModel):
    __tablename__ = "user"

    username: Mapped[Username] = mapped_column(
        UsernameType,
        nullable=False,
    )
    telegram_id: Mapped[TelegramID] = mapped_column(
        TelegramIDType,
        nullable=False,
        unique=True,
    )

    events: Mapped[list["Event"]] = relationship(
        back_populates="user",
        order_by="desc(Event.created_at)",
    )


class Event(TimedBaseModel):
    __tablename__ = "event"

    title: Mapped[Title] = mapped_column(
        TitleType,
        nullable=False,
        unique=False,
    )
    user_id: Mapped[OID] = mapped_column(
        ForeignKey("user.id"),
    )
    deposit: Mapped[IntegerVO] = mapped_column(
        IntegerType,
        nullable=False,
        default=IntegerVO(0),
    )

    bets: Mapped[list["Bet"]] = relationship(
        back_populates="event",
        cascade="all, delete-orphan",
        order_by="desc(Bet.created_at)",
    )
    user: Mapped["User"] = relationship(back_populates="events")


class Bet(TimedBaseModel):
    __tablename__ = "bet"

    event_id: Mapped[OID] = mapped_column(
        ForeignKey("event.id", ondelete="CASCADE"),
    )
    amount: Mapped[IntegerVO] = mapped_column(
        IntegerType,
        nullable=False,
        default=IntegerVO(0),
    )
    ratio: Mapped[Ratio] = mapped_column(
        RatioType,
        nullable=False,
        default=Ratio(1.0),
    )
    outcome: Mapped[Outcome] = mapped_column(
        Enum(Outcome, name="outcome_enum", create_constraint=True),
    )

    event: Mapped["Event"] = relationship(
        back_populates="bets",
        passive_deletes=True,
    )
