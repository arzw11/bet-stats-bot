from faker import Faker

from domain.entities.user import User
from domain.values.user import (
    TelegramID,
    Username,
)


def test_create_user(faker: Faker):
    username = Username(faker.name())
    telegram_id = TelegramID(faker.random_int(min=7, max=32))
    user = User(
        username=username,
        telegram_id=telegram_id,
    )

    assert user.username == username, f"{user=}"
    assert user.telegram_id == telegram_id, f"{user=}"

    user1 = User(
        username=Username(faker.name()),
        telegram_id=telegram_id,
    )

    assert user == user1, f"{user1=}"
