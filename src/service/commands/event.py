from dataclasses import dataclass

from domain.entities.event import Event
from domain.values.base import OID
from service.commands.base import (
    BaseCommand,
    CommandHandler,
)
from service.uow.base import AbstractUnitOfWork


@dataclass(frozen=True)
class AddEventCommand(BaseCommand):
    event: Event


@dataclass(frozen=True)
class GetEventByIDCommand(BaseCommand):
    id: OID # noqa


@dataclass(frozen=True)
class GetListEventByUserIDCommand(BaseCommand):
    user_id: OID


@dataclass(frozen=True)
class UpdateEventByIDCommand(BaseCommand):
    id: OID # noqa
    event: Event


@dataclass(frozen=True)
class DeleteEventByIDCommand(BaseCommand):
    id: OID # noqa


@dataclass(frozen=True)
class AddEventCommandHandler(CommandHandler[AddEventCommand, None]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: AddEventCommand) -> None:
        async with self.unit_of_work:
            await self.unit_of_work.event_repository.add(event=command.event)


@dataclass(frozen=True)
class GetEventByIDCommandHandler(CommandHandler[GetEventByIDCommand, Event]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: GetEventByIDCommand) -> Event:
        async with self.unit_of_work:
            return await self.unit_of_work.event_repository.get_by_id(id=command.id) # noqa


@dataclass(frozen=True)
class GetListEventByUserIDCommandHandler(CommandHandler[GetListEventByUserIDCommand, list[Event]]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: GetListEventByUserIDCommand) -> list[Event]:
        async with self.unit_of_work:
            return await self.unit_of_work.event_repository.get_list_by_user_id(user_id=command.user_id)


@dataclass(frozen=True)
class UpdateEventByIDCommandHandler(CommandHandler[UpdateEventByIDCommand, Event]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: UpdateEventByIDCommand) -> Event:
        async with self.unit_of_work:
            return await self.unit_of_work.event_repository.update_by_id(
                id=command.id, # noqa
                event=command.event,
            )


@dataclass(frozen=True)
class DeleteEventByIDCommandHandler(CommandHandler[DeleteEventByIDCommand, Event]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: DeleteEventByIDCommand) -> Event:
        async with self.unit_of_work:
            return await self.unit_of_work.event_repository.delete_by_id(id=command.id) # noqa
