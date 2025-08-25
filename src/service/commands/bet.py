from dataclasses import dataclass

from domain.entities.bet import Bet
from domain.values.base import OID
from infra.repositories.bet.base import BaseBetRepository
from service.commands.base import (
    BaseCommand,
    CommandHandler,
)


@dataclass(frozen=True)
class AddBetCommand(BaseCommand):
    bet: Bet


@dataclass(frozen=True)
class GetBetByIDCommand(BaseCommand):
    id: OID # noqa


@dataclass(frozen=True)
class GetListBetByEventIDCommand(BaseCommand):
    event_id: OID


@dataclass(frozen=True)
class UpdateBetByIDCommand(BaseCommand):
    id: OID # noqa
    bet: Bet


@dataclass(frozen=True)
class DeleteBetByIDCommand(BaseCommand):
    id: OID # noqa


@dataclass(frozen=True)
class AddBetCommandHandler(CommandHandler[AddBetCommand, None]):
    bet_repository: BaseBetRepository

    async def handle(self, command: AddBetCommand) -> None:
        return await self.bet_repository.add(bet=command.bet)


@dataclass(frozen=True)
class GetBetByIDCommandHandler(CommandHandler[GetBetByIDCommand, Bet]):
    bet_repository: BaseBetRepository

    async def handle(self, command: GetBetByIDCommand) -> Bet:
        return await self.bet_repository.get_by_id(command.id)


@dataclass(frozen=True)
class GetListBetByEventIDCommandHandler(CommandHandler[GetListBetByEventIDCommand, list[Bet]]):
    bet_repository: BaseBetRepository

    async def handle(self, command: GetListBetByEventIDCommand) -> list[Bet]:
        return await self.bet_repository.get_list_by_event_id(event_id=command.event_id)


@dataclass(frozen=True)
class UpdateBetByIDCommandHandler(CommandHandler[UpdateBetByIDCommand, Bet]):
    bet_repository: BaseBetRepository

    async def handle(self, command: UpdateBetByIDCommand) -> Bet:
        return await self.bet_repository.update_by_id(
            id=command.id,
            bet=command.bet,
        )


@dataclass(frozen=True)
class DeleteBetByIDCommandHandler(CommandHandler[DeleteBetByIDCommand, Bet]):
    bet_repository: BaseBetRepository

    async def handle(self, command: DeleteBetByIDCommand) -> Bet:
        return await self.bet_repository.delete_by_id(id=command.id)
