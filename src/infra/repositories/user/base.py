from abc import (
    ABC,
    abstractmethod,
)
from dataclasses import dataclass

from domain.entities.user import User
from domain.values.user import TelegramID


@dataclass
class BaseUserRepository(ABC):
    @abstractmethod
    async def add(self, user: User):
        ...

    @abstractmethod
    async def get_by_telegram_id(self, telegram_id: TelegramID) -> User:
        ...

    @abstractmethod
    async def update_by_telegram_id(self, telegram_id: TelegramID, user: User) -> User:
        ...

    @abstractmethod
    async def delete_by_telegram_id(self, telegram_id: TelegramID) -> User:
        ...
