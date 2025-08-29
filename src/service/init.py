from functools import lru_cache

from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    create_async_engine,
)

from punq import (
    Container,
    Scope,
)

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
from service.uow.base import AbstractUnitOfWork
from service.uow.sql_uow import SqlAlchemyUnitOfWork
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
    engine = create_async_engine(
        settings.DATABASE_URL,
        pool_size=10,
        max_overflow=5,
        pool_pre_ping=True,
        pool_recycle=240,
        pool_timeout=30,
    )
    async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

    container.register(
        service=async_sessionmaker,
        factory=lambda: async_session_maker,
        scope=Scope.singleton,
    )

    def init_sql_uow() -> AbstractUnitOfWork:
        session_factory = container.resolve(async_sessionmaker)
        return SqlAlchemyUnitOfWork(session_factory=session_factory)

    container.register(
        service=AbstractUnitOfWork,
        factory=init_sql_uow,
        scope=Scope.transient,
    )

    # # User command handlers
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
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )
        get_user_by_telegram_id_handler = GetUserByTelegramIDCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )

        # Event command handlers
        add_event_handler = AddEventCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )
        get_event_by_id_handler = GetEventByIDCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )
        get_list_event_by_user_id_handler = GetListEventByUserIDCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )
        update_event_by_id_handler = UpdateEventByIDCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )
        delete_event_by_id_handler = DeleteEventByIDCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )

        # Bet command handlers
        add_bet_handler = AddBetCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )
        get_bet_by_id_handler = GetBetByIDCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )
        get_list_bet_by_event_id_handler = GetListBetByEventIDCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )
        update_bet_by_id_handler = UpdateBetByIDCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )
        delete_bet_by_id_handler = DeleteBetByIDCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )

        # Stat command handlers
        get_event_stat_handler = GetEventStatCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
        )
        get_all_time_stat_handler = GetAllTimeStatCommandHandler(
            unit_of_work=container.resolve(AbstractUnitOfWork),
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
