from dataclasses import dataclass

from domain.entities.user import User
from domain.values.user import TelegramID
from infra.repositories.user.base import BaseUserRepository
from service.commands.base import (
    BaseCommand,
    CommandHandler,
)


@dataclass(frozen=True)
class AddUserCommand(BaseCommand):
    user: User


@dataclass(frozen=True)
class GetUserByTelegramIDCommand(BaseCommand):
    telegram_id: TelegramID


@dataclass(frozen=True)
class GetUserByTelegramIDCommandHandler(CommandHandler[GetUserByTelegramIDCommand, User]):
    user_repository: BaseUserRepository

    async def handle(self, command: GetUserByTelegramIDCommand) -> User:
        return await self.user_repository.get_by_telegram_id(telegram_id=command.telegram_id)


@dataclass(frozen=True)
class AddUserCommandHandler(CommandHandler[AddUserCommand, None]):
    user_repository: BaseUserRepository

    async def handle(self, command: AddUserCommand) -> None:
        await self.user_repository.add(user=command.user)
