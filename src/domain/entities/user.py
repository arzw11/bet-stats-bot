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


@dataclass(eq=False)
class User(BaseEntity):
    username: Username
    telegram_id: TelegramID
    events: list[Event] = field(
        default_factory=list,
        kw_only=True,
    )

    def add_event(self, event: Event):
        self.events.append(event)
