from dataclasses import dataclass

from domain.entities.user import User
from domain.values.user import TelegramID
from service.commands.base import (
    BaseCommand,
    CommandHandler,
)
from service.uow.base import AbstractUnitOfWork


@dataclass(frozen=True)
class AddUserCommand(BaseCommand):
    user: User


@dataclass(frozen=True)
class GetUserByTelegramIDCommand(BaseCommand):
    telegram_id: TelegramID


@dataclass(frozen=True)
class GetUserByTelegramIDCommandHandler(CommandHandler[GetUserByTelegramIDCommand, User]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: GetUserByTelegramIDCommand) -> User:
        async with self.unit_of_work:
            return await self.unit_of_work.user_repository.get_by_telegram_id(telegram_id=command.telegram_id)


@dataclass(frozen=True)
class AddUserCommandHandler(CommandHandler[AddUserCommand, None]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: AddUserCommand) -> None:
        async with self.unit_of_work:
            await self.unit_of_work.user_repository.add(user=command.user)
