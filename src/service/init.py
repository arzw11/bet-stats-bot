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

from infra.repositories.bet.base import BaseBetRepository
from infra.repositories.bet.sql import SQLBetRepository
from infra.repositories.event.base import BaseEventRepository
from infra.repositories.event.sql import SQLEventRepository
from infra.repositories.user.base import BaseUserRepository
from infra.repositories.user.sql import SQLUserRepository
from service.commands.bet import (
    AddBetCommand,
    AddBetCommandHandler,
    DeleteBetByIDCommand,
    DeleteBetByIDCommandHandler,
    GetBetByIDCommand,
    GetBetByIDCommandHandler,
    GetListBetByEventIDCommand,
    GetListBetByEventIDCommandHandler,
    UpdateBetByIDCommand,
    UpdateBetByIDCommandHandler,
)
from service.commands.event import (
    AddEventCommand,
    AddEventCommandHandler,
    DeleteEventByIDCommand,
    DeleteEventByIDCommandHandler,
    GetEventByIDCommand,
    GetEventByIDCommandHandler,
    GetListEventByUserIDCommand,
    GetListEventByUserIDCommandHandler,
    UpdateEventByIDCommand,
    UpdateEventByIDCommandHandler,
)
from service.commands.stats import (
    GetAllTimeStatCommand,
    GetAllTimeStatCommandHandler,
    GetEventStatCommand,
    GetEventStatCommandHandler,
)
from service.commands.user import (
    AddUserCommand,
    AddUserCommandHandler,
    GetUserByTelegramIDCommand,
    GetUserByTelegramIDCommandHandler,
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

    def init_sql_user_repository() -> BaseUserRepository:
        return SQLUserRepository(
            _session=container.resolve(AsyncSession),
        )

    def init_sql_event_repository() -> BaseEventRepository:
        return SQLEventRepository(
            _session=container.resolve(AsyncSession),
        )

    def init_sql_bet_repository() -> BaseBetRepository:
        return SQLBetRepository(
            _session=container.resolve(AsyncSession),
        )

    container.register(
        service=BaseUserRepository,
        factory=init_sql_user_repository,
        scope=Scope.singleton,
    )
    container.register(
        service=BaseEventRepository,
        factory=init_sql_event_repository,
        scope=Scope.singleton,
    )
    container.register(
        service=BaseBetRepository,
        factory=init_sql_bet_repository,
        scope=Scope.singleton,
    )

    # User command handlers
    container.register(AddUserCommandHandler)
    container.register(GetUserByTelegramIDCommandHandler)

    # Event command handlers
    container.register(AddEventCommandHandler)
    container.register(GetEventByIDCommandHandler)
    container.register(GetListEventByUserIDCommandHandler)
    container.register(UpdateEventByIDCommandHandler)
    container.register(DeleteEventByIDCommandHandler)

    # Bet command handlers
    container.register(AddBetCommandHandler)
    container.register(GetBetByIDCommandHandler)
    container.register(GetListBetByEventIDCommandHandler)
    container.register(UpdateBetByIDCommandHandler)
    container.register(DeleteBetByIDCommandHandler)

    # Stat command handlers
    container.register(GetEventStatCommandHandler)
    container.register(GetAllTimeStatCommandHandler)

    def init_mediator() -> Mediator:
        mediator = Mediator()

        # User command handlers
        add_user_handler = AddUserCommandHandler(
            user_repository=container.resolve(BaseUserRepository),
        )
        get_user_by_telegram_id_handler = GetUserByTelegramIDCommandHandler(
            user_repository=container.resolve(BaseUserRepository),
        )

        # Event command handlers
        add_event_handler = AddEventCommandHandler(
            event_repository=container.resolve(BaseEventRepository),
        )
        get_event_by_id_handler = GetEventByIDCommandHandler(
            event_repository=container.resolve(BaseEventRepository),
        )
        get_list_event_by_user_id_handler = GetListEventByUserIDCommandHandler(
            event_repository=container.resolve(BaseEventRepository),
        )
        update_event_by_id_handler = UpdateEventByIDCommandHandler(
            event_repository=container.resolve(BaseEventRepository),
        )
        delete_event_by_id_handler = DeleteEventByIDCommandHandler(
            event_repository=container.resolve(BaseEventRepository),
        )

        # Bet command handlers
        add_bet_handler = AddBetCommandHandler(
            bet_repository=container.resolve(BaseBetRepository),
        )
        get_bet_by_id_handler = GetBetByIDCommandHandler(
            bet_repository=container.resolve(BaseBetRepository),
        )
        get_list_bet_by_event_id_handler = GetListBetByEventIDCommandHandler(
            bet_repository=container.resolve(BaseBetRepository),
        )
        update_bet_by_id_handler = UpdateBetByIDCommandHandler(
            bet_repository=container.resolve(BaseBetRepository),
        )
        delete_bet_by_id_handler = DeleteBetByIDCommandHandler(
            bet_repository=container.resolve(BaseBetRepository),
        )

        # Stat command handlers
        get_event_stat_handler = GetEventStatCommandHandler(
            bet_repository=container.resolve(BaseBetRepository),
            event_repository=container.resolve(BaseEventRepository),
        )
        get_all_time_stat_handler = GetAllTimeStatCommandHandler(
            event_repository=container.resolve(BaseEventRepository),
            mediator=mediator,
        )

        # User command handlers
        mediator.register_command(
            AddUserCommand,
            [add_user_handler],
        )
        mediator.register_command(
            GetUserByTelegramIDCommand,
            [get_user_by_telegram_id_handler],
        )

        # Event command handlers
        mediator.register_command(
            AddEventCommand,
            [add_event_handler],
        )
        mediator.register_command(
            GetEventByIDCommand,
            [get_event_by_id_handler],
        )
        mediator.register_command(
            GetListEventByUserIDCommand,
            [get_list_event_by_user_id_handler],
        )
        mediator.register_command(
            UpdateEventByIDCommand,
            [update_event_by_id_handler],
        )
        mediator.register_command(
            DeleteEventByIDCommand,
            [delete_event_by_id_handler],
        )

        # Bet command handlers
        mediator.register_command(
            AddBetCommand,
            [add_bet_handler],
        )
        mediator.register_command(
            GetBetByIDCommand,
            [get_bet_by_id_handler],
        )
        mediator.register_command(
            GetListBetByEventIDCommand,
            [get_list_bet_by_event_id_handler],
        )
        mediator.register_command(
            UpdateBetByIDCommand,
            [update_bet_by_id_handler],
        )
        mediator.register_command(
            DeleteBetByIDCommand,
            [delete_bet_by_id_handler],
        )

        # Stat command handlers
        mediator.register_command(
            GetEventStatCommand,
            [get_event_stat_handler],
        )
        mediator.register_command(
            GetAllTimeStatCommand,
            [get_all_time_stat_handler],
        )

        return mediator

    container.register(
        service=Mediator,
        factory=init_mediator,
    )

    return container
