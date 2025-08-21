import pytest
from faker import Faker
from punq import Container

from domain.entities.user import User
from domain.values.user import (
    TelegramID,
    Username,
)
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
def user(faker: Faker) -> User:
    return User(
        username=Username(faker.name()),
        telegram_id=TelegramID(faker.random_int(min=1, max=1000000)),
    )
