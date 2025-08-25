from dataclasses import dataclass

from domain.entities.event import Event
from domain.values.base import OID
from infra.repositories.event.base import BaseEventRepository
from service.commands.base import (
    BaseCommand,
    CommandHandler,
)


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
    event_repository: BaseEventRepository

    async def handle(self, command: AddEventCommand) -> None:
        await self.event_repository.add(event=command.event)


@dataclass(frozen=True)
class GetEventByIDCommandHandler(CommandHandler[GetEventByIDCommand, Event]):
    event_repository: BaseEventRepository

    async def handle(self, command: GetEventByIDCommand) -> Event:
        return await self.event_repository.get_by_id(id=command.id) # noqa


@dataclass(frozen=True)
class GetListEventByUserIDCommandHandler(CommandHandler[GetListEventByUserIDCommand, list[Event]]):
    event_repository: BaseEventRepository

    async def handle(self, command: GetListEventByUserIDCommand) -> list[Event]:
        return await self.event_repository.get_list_by_user_id(user_id=command.user_id)


@dataclass(frozen=True)
class UpdateEventByIDCommandHandler(CommandHandler[UpdateEventByIDCommand, Event]):
    event_repository: BaseEventRepository

    async def handle(self, command: UpdateEventByIDCommand) -> Event:
        return await self.event_repository.update_by_id(
            id=command.id, # noqa
            event=command.event,
        )


@dataclass(frozen=True)
class DeleteEventByIDCommandHandler(CommandHandler[DeleteEventByIDCommand, Event]):
    event_repository: BaseEventRepository

    async def handle(self, command: DeleteEventByIDCommand) -> Event:
        return await self.event_repository.delete_by_id(id=command.id) # noqa
