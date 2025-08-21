from dataclasses import (
    dataclass,
    field,
)

from domain.entities.event import Event
from domain.exceptions.event import (
    EventExistException,
    EventNotFoundException,
)
from domain.values.base import OID
from infra.repositories.event.base import BaseEventRepository


@dataclass
class MemoryEventRepository(BaseEventRepository):
    _events: list[Event] = field(
        default_factory=list,
        kw_only=True,
    )

    async def add(self, event: Event):
        if any(existing_event == event for existing_event in self._events):
            raise EventExistException(text=event.title.as_generic_type())
        self._events.append(event)

    async def get_by_id(self, id: OID) -> Event: # noqa
        try:
            return next(event for event in self._events if event.oid == id)

        except StopIteration:
            raise EventNotFoundException(text=id.as_generic_type())

    async def get_list_by_user_id(self, user_id: OID) -> list[Event]:
        result = []
        for event in self._events:
            if event.user_id == user_id:
                result.append(event)
        return result

    async def update_by_id(self, id: OID, event: Event) -> Event: # noqa
        for index, existing_event in enumerate(self._events):
            if existing_event.oid == id:
                self._events.pop(index)
                self._events.append(event)
                return event

        raise EventNotFoundException(text=id.as_generic_type())

    async def delete_by_id(self, id: OID) -> Event: # noqa
        for index, event in enumerate(self._events):
            if event.oid == id:
                return self._events.pop(index)

        raise EventNotFoundException(text=id.as_generic_type())
