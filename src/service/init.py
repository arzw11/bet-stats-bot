from functools import lru_cache
from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    AsyncSession,
    create_async_engine,
)

from punq import (
    Container,
    Scope,
)

from service.mediator.base import Mediator
from settings.config import Settings


@lru_cache(1)
def init_container() -> Container:
    return _init_container()


def _init_container() -> Container:
    container = Container()

    container.register(
        service=Settings,
        instance=Settings(),
        scope=Scope.singleton,
    )
    settings: Settings = container.resolve(Settings)
    engine = create_async_engine(settings.DATABASE_URL)
    async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

    async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
        async with async_session_maker() as session:
            yield session

    container.register(service=AsyncSession, factory=get_async_session, scope=Scope.transient)

    def init_mediator() -> Mediator:
        mediator = Mediator()

        return mediator

    container.register(
        service=Mediator,
        factory=init_mediator,
    )

    return container
