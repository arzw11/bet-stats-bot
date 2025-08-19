from dataclasses import (
    dataclass,
    field,
)

from domain.entities.base import BaseEntity
from domain.entities.event import Event
from domain.values.user import (
    TelegramID,
    Username,
)


@dataclass
class User(BaseEntity):
    username: Username
    telegram_id: TelegramID
    events: list[Event] = field(
        default_factory=list,
        kw_only=True,
    )

    def __hash__(self) -> int:
        return hash(self.telegram_id)

    def __eq__(self, __value: "User") -> bool:
        return self.telegram_id == __value.telegram_id

    def add_event(self, event: Event):
        self.events.append(event)
