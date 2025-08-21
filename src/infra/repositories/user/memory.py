from dataclasses import (
    dataclass,
    field,
)

from domain.entities.user import User
from domain.exceptions.user import (
    UserExistException,
    UserNotFoundException,
)
from domain.values.user import TelegramID
from infra.repositories.user.base import BaseUserRepository


@dataclass
class MemoryUserRepository(BaseUserRepository):
    _users: list[User] = field(
        default_factory=list,
        kw_only=True,
    )

    async def add(self, user: User):
        if any(existing_user == user for existing_user in self._users):
            raise UserExistException(user.telegram_id.as_generic_type())
        self._users.append(user)

    async def get_by_telegram_id(self, telegram_id: TelegramID) -> User:
        try:
            return next(user for user in self._users if user.telegram_id == telegram_id)

        except StopIteration:
            raise UserNotFoundException(telegram_id.as_generic_type())

    async def update_by_telegram_id(self, telegram_id: TelegramID, user: User) -> User:
        for index, existing_user in enumerate(self._users):
            if existing_user.telegram_id == telegram_id:
                self._users.pop(index)
                self._users.append(user)
                return user

        raise UserNotFoundException(telegram_id.as_generic_type())

    async def delete_by_telegram_id(self, telegram_id: TelegramID) -> User:
        for index, existing_user in enumerate(self._users):
            if existing_user.telegram_id == telegram_id:
                return self._users.pop(index)

        raise UserNotFoundException(telegram_id.as_generic_type())
