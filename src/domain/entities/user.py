from dataclasses import dataclass

from domain.entities.base import BaseEntity
from domain.values.user import (
    TelegramID,
    Username,
)


@dataclass
class User(BaseEntity):
    username: Username
    telegram_id: TelegramID

    def __hash__(self) -> int:
        return hash(self.telegram_id)

    def __eq__(self, __value: "User") -> bool:
        return self.telegram_id == __value.telegram_id
