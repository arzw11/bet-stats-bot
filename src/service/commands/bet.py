from dataclasses import dataclass

from domain.entities.bet import Bet
from domain.values.base import OID
from service.commands.base import (
    BaseCommand,
    CommandHandler,
)
from service.uow.base import AbstractUnitOfWork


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
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: AddBetCommand) -> None:
        async with self.unit_of_work:
            return await self.unit_of_work.bet_repository.add(bet=command.bet)


@dataclass(frozen=True)
class GetBetByIDCommandHandler(CommandHandler[GetBetByIDCommand, Bet]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: GetBetByIDCommand) -> Bet:
        async with self.unit_of_work:
            return await self.unit_of_work.bet_repository.get_by_id(command.id)


@dataclass(frozen=True)
class GetListBetByEventIDCommandHandler(CommandHandler[GetListBetByEventIDCommand, list[Bet]]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: GetListBetByEventIDCommand) -> list[Bet]:
        async with self.unit_of_work:
            return await self.unit_of_work.bet_repository.get_list_by_event_id(event_id=command.event_id)


@dataclass(frozen=True)
class UpdateBetByIDCommandHandler(CommandHandler[UpdateBetByIDCommand, Bet]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: UpdateBetByIDCommand) -> Bet:
        async with self.unit_of_work:
            return await self.unit_of_work.bet_repository.update_by_id(
                id=command.id,
                bet=command.bet,
            )


@dataclass(frozen=True)
class DeleteBetByIDCommandHandler(CommandHandler[DeleteBetByIDCommand, Bet]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: DeleteBetByIDCommand) -> Bet:
        async with self.unit_of_work:
            return await self.unit_of_work.bet_repository.delete_by_id(id=command.id)
