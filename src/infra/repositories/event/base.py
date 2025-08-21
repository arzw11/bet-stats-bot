from abc import (
    ABC,
    abstractmethod,
)
from dataclasses import dataclass

from domain.entities.event import Event
from domain.values.base import OID


@dataclass
class BaseEventRepository(ABC):
    @abstractmethod
    async def add(self, event: Event):
        ...

    @abstractmethod
    async def get_by_id(self, id: OID) -> Event: # noqa
        ...

    @abstractmethod
    async def get_list_by_user_id(self, user_id: OID) -> list[Event]:
        ...

    @abstractmethod
    async def update_by_id(self, id: OID, event: Event) -> Event: # noqa
        ...

    @abstractmethod
    async def delete_by_id(self, id: OID) -> Event: # noqa
        ...
