from abc import (
    ABC,
    abstractmethod,
)
from dataclasses import dataclass

from domain.entities.bet import Bet
from domain.values.base import OID


@dataclass
class BaseBetRepository(ABC):
    @abstractmethod
    async def add(self, bet: Bet):
        ...

    @abstractmethod
    async def get_by_id(self, id: OID) -> Bet: # noqa
        ...

    @abstractmethod
    async def get_list_by_event_id(self, event_id: OID) -> list[Bet]:
        ...

    @abstractmethod
    async def update_by_id(self, id: OID, bet: Bet) -> Bet: # noqa
        ...

    @abstractmethod
    async def delete_by_id(self, id: OID) -> Bet: # noqa
        ...
