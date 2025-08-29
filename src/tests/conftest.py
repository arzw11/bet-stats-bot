
from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    create_async_engine,
)

import pytest
import pytest_asyncio
from faker import Faker
from punq import Container

from domain.entities.bet import (
    Bet,
    Outcome,
)
from domain.entities.event import Event
from domain.entities.user import User
from domain.values.base import (
    Integer,
    OID,
)
from domain.values.bet import Ratio
from domain.values.event import Title
from domain.values.user import (
    TelegramID,
    Username,
)
from infra.orm.base import Base
from service.mediator.base import Mediator
from service.uow.base import AbstractUnitOfWork
from tests.fixtures import init_dummy_container


@pytest.fixture()
def faker() -> Faker:
    return Faker()


@pytest.fixture(scope="function")
def container() -> Container:
    return init_dummy_container()


@pytest.fixture()
def mediator(container: Container) -> Mediator:
    return container.resolve(Mediator)


@pytest.fixture()
def uow(container: Container) -> AbstractUnitOfWork:
    return container.resolve(AbstractUnitOfWork)


@pytest.fixture()
def event(faker: Faker) -> Event:
    return Event(
        title=Title(faker.text(max_nb_chars=64)),
        user_id=OID.create(),
        deposit=Integer(faker.random_int(min=1, max=10000)),
    )


@pytest.fixture()
def bet(faker: Faker) -> Bet:
    return Bet(
        event_id=OID.create(),
        amount=Integer(faker.random_int(min=1)),
        ratio=Ratio(round(faker.pyfloat(min_value=1, max_value=10, right_digits=2), 2)),
        outcome=Outcome.WIN,
    )


@pytest.fixture()
def user(faker: Faker) -> User:
    return User(
        username=Username(faker.name()),
        telegram_id=TelegramID(faker.random_int(min=1, max=1000000)),
    )


@pytest_asyncio.fixture(scope="function")
async def async_engine():
    async_engine = create_async_engine("sqlite+aiosqlite:///:memory:")
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield async_engine


@pytest_asyncio.fixture()
async def session_factory(async_engine):
    yield async_sessionmaker(async_engine, expire_on_commit=False)
