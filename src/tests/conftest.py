import pytest
from faker import Faker
from punq import Container

from domain.entities.event import Event
from domain.entities.user import User
from domain.values.base import (
    Integer,
    OID,
)
from domain.values.event import Title
from domain.values.user import (
    TelegramID,
    Username,
)
from infra.repositories.event.base import BaseEventRepository
from infra.repositories.user.base import BaseUserRepository
from tests.fixtures import init_dummy_container


@pytest.fixture()
def faker() -> Faker:
    return Faker()


@pytest.fixture(scope="function")
def container() -> Container:
    return init_dummy_container()


@pytest.fixture()
def user_repository(container: Container) -> BaseUserRepository:
    return container.resolve(BaseUserRepository)


@pytest.fixture()
def event_repository(container: Container) -> BaseEventRepository:
    return container.resolve(BaseEventRepository)


@pytest.fixture()
def event(faker: Faker) -> Event:
    return Event(
        title=Title(faker.text(max_nb_chars=64)),
        user_id=OID.create,
        deposit=Integer(faker.random_int(min=1, max=10000)),
    )


@pytest.fixture()
def user(faker: Faker) -> User:
    return User(
        username=Username(faker.name()),
        telegram_id=TelegramID(faker.random_int(min=1, max=1000000)),
    )
