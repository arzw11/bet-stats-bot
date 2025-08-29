from abc import (
    ABC,
    abstractmethod,
)
from dataclasses import (
    dataclass,
    field,
)
from types import TracebackType
from typing import Optional

from infra.repositories.bet.base import BaseBetRepository
from infra.repositories.event.base import BaseEventRepository
from infra.repositories.user.base import BaseUserRepository


@dataclass
class AbstractUnitOfWork(ABC):
    user_repository: Optional[BaseUserRepository] = field(
        default=None,
        kw_only=True,
    )
    event_repository: Optional[BaseEventRepository] = field(
        default=None,
        kw_only=True,
    )
    bet_repository: Optional[BaseBetRepository] = field(
        default=None,
        kw_only=True,
    )

    async def __aenter__(self):
        return self

    async def __aexit__(
        self,
        exc_type: Optional[type[BaseException]],
        exc_val: Optional[BaseException],
        exc_tb: Optional[TracebackType],
    ):
        if exc_type is None:
            await self.commit()
        else:
            await self.rollback()

    @abstractmethod
    async def commit(self):
        ...

    @abstractmethod
    async def rollback(self):
        ...
