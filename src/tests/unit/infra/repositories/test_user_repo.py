import copy

import pytest
from faker import Faker

from domain.entities.user import User
from domain.exceptions.user import (
    UserExistException,
    UserNotFoundException,
)
from domain.values.user import TelegramID
from infra.repositories.user.base import BaseUserRepository


@pytest.mark.asyncio
async def test_user_repository_add_success(
    user: User,
    user_repository: BaseUserRepository,
):
    await user_repository.add(user=user)
    result: User = user_repository._users[0]

    assert len(user_repository._users) == 1, f"{user_repository._users=}"
    assert result == user, f"{result=}"


@pytest.mark.asyncio
async def test_user_repository_add_fail(
    user: User,
    user_repository: BaseUserRepository,
):
    user_repository._users.append(user)

    with pytest.raises(UserExistException):
        await user_repository.add(user=user)


@pytest.mark.asyncio
async def test_user_repository_get_by_telegram_id_success(
    user: User,
    user_repository: BaseUserRepository,
):
    user_repository._users.append(user)

    result: User = await user_repository.get_by_telegram_id(telegram_id=user.telegram_id)
    assert result == user, f"{result=}"
    assert result.telegram_id == user.telegram_id, f"{result=}"
    assert result.username == user.username, f"{result=}"


@pytest.mark.asyncio
async def test_user_repository_get_by_telegram_id_fail(
    user: User,
    user_repository: BaseUserRepository,
):
    with pytest.raises(UserNotFoundException):
        await user_repository.get_by_telegram_id(telegram_id=user.telegram_id)


@pytest.mark.asyncio
async def test_user_repository_update_by_telegram_id_success(
    user: User,
    user_repository: BaseUserRepository,
    faker: Faker,
):
    user_repository._users.append(user)
    telegram_id = TelegramID(faker.random_int(min=1, max=10000))
    copy_user = copy.deepcopy(user)
    copy_user.telegram_id = telegram_id

    result: User = await user_repository.update_by_telegram_id(
        telegram_id=user.telegram_id,
        user=copy_user,
    )

    assert result == copy_user, f"{result=}"
    assert result.telegram_id != user.telegram_id, f"{result=}"


@pytest.mark.asyncio
async def test_user_repository_update_by_telegram_id_fail(
    user: User,
    user_repository: BaseUserRepository,
):
    with pytest.raises(UserNotFoundException):
        await user_repository.update_by_telegram_id(
            telegram_id=user.telegram_id,
            user=user,
        )


@pytest.mark.asyncio
async def test_user_repository_delete_by_telegram_id_success(
    user: User,
    user_repository: BaseUserRepository,
):
    user_repository._users.append(user)
    result: User = await user_repository.delete_by_telegram_id(user.telegram_id)

    assert len(user_repository._users) == 0, f"{user_repository._users}"
    assert result == user, f"{result=}"


@pytest.mark.asyncio
async def test_user_repository_delete_by_telegram_id_fail(
    user: User,
    user_repository: BaseUserRepository,
):
    with pytest.raises(UserNotFoundException):
        await user_repository.delete_by_telegram_id(telegram_id=user.telegram_id)
