from punq import (
    Container,
    Scope,
)

from infra.repositories.user.base import BaseUserRepository
from infra.repositories.user.memory import MemoryUserRepository
from service.init import _init_container


def init_dummy_container() -> Container:
    container = _init_container()

    container.register(
        service=BaseUserRepository,
        factory=MemoryUserRepository,
        scope=Scope.singleton,
    )

    return container
