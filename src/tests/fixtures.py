from punq import (
    Container,
    Scope,
)

from infra.repositories.bet.base import BaseBetRepository
from infra.repositories.bet.memory import MemoryBetRepository
from infra.repositories.event.base import BaseEventRepository
from infra.repositories.event.memory import MemoryEventRepository
from infra.repositories.user.base import BaseUserRepository
from infra.repositories.user.memory import MemoryUserRepository
from service.init import _init_container
from service.uow.base import AbstractUnitOfWork
from service.uow.memory import MemoryUnitOfWork


def init_dummy_container() -> Container:
    container = _init_container()

    container.register(
        service=BaseUserRepository,
        factory=MemoryUserRepository,
        scope=Scope.singleton,
    )
    container.register(
        service=BaseEventRepository,
        factory=MemoryEventRepository,
        scope=Scope.singleton,
    )
    container.register(
        service=BaseBetRepository,
        factory=MemoryBetRepository,
        scope=Scope.singleton,
    )

    def init_memory_uow() -> MemoryUnitOfWork:
        return MemoryUnitOfWork(
            user_repository=container.resolve(BaseUserRepository),
            event_repository=container.resolve(BaseEventRepository),
            bet_repository=container.resolve(BaseBetRepository),
        )

    container.register(
        service=AbstractUnitOfWork,
        factory=init_memory_uow,
        scope=Scope.singleton,
    )

    return container
