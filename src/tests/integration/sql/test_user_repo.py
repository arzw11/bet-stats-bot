import copy

import pytest
from faker import Faker

from domain.entities.user import User
from domain.exceptions.user import (
    UserExistException,
    UserNotFoundException,
)
from domain.values.user import TelegramID
from infra.repositories.user.sql import SQLUserRepository


@pytest.mark.asyncio
async def test_sql_user_repository_add_and_get_by_telegram_id_success(
    user: User,
    sql_user_repo: SQLUserRepository,
):
    await sql_user_repo.add(user=user)
    result: User = await sql_user_repo.get_by_telegram_id(telegram_id=user.telegram_id)

    assert isinstance(user, User), f"{result=}"
    assert result == user, f"{result=}"


@pytest.mark.asyncio
async def test_sql_user_repository_add_fail(
    user: User,
    sql_user_repo: SQLUserRepository,
):
    await sql_user_repo.add(user=user)
    with pytest.raises(UserExistException):
        await sql_user_repo.add(user=user)


@pytest.mark.asyncio
async def test_sql_user_repository_get_by_telegram_id_fail(
    user: User,
    sql_user_repo: SQLUserRepository,
):
    with pytest.raises(UserNotFoundException):
        await sql_user_repo.get_by_telegram_id(telegram_id=user.telegram_id)


@pytest.mark.asyncio
async def test_sql_user_repository_update_by_telegram_id_success(
    user: User,
    sql_user_repo: SQLUserRepository,
    faker: Faker,
):
    await sql_user_repo.add(user=user)
    copy_user = copy.deepcopy(user)
    copy_user.telegram_id = TelegramID(faker.random_int(min=1))

    result: User = await sql_user_repo.update_by_telegram_id(
        telegram_id=user.telegram_id,
        user=copy_user,
    )

    assert isinstance(result, User), f"{result=}"
    assert result == user, f"{result=}"
    assert result.telegram_id == copy_user.telegram_id, f"{result=}"
    assert result.telegram_id != user.telegram_id, f"{result=}"


@pytest.mark.asyncio
async def test_sql_user_repository_update_by_telegram_id_fail(
    user: User,
    sql_user_repo: SQLUserRepository,
):
    with pytest.raises(UserNotFoundException):
        await sql_user_repo.update_by_telegram_id(
            telegram_id=user.telegram_id,
            user=user,
        )


@pytest.mark.asyncio
async def test_sql_user_repository_delete_by_telegram_id_success(
    user: User,
    sql_user_repo: SQLUserRepository,
):
    await sql_user_repo.add(user=user)
    result: User = await sql_user_repo.delete_by_telegram_id(telegram_id=user.telegram_id)

    assert isinstance(result, User), f"{result=}"
    assert result == user, f"{result=}"


@pytest.mark.asyncio
async def test_sql_user_repository_delete_by_telegram_id_fail(
    user: User,
    sql_user_repo: SQLUserRepository,
):
    with pytest.raises(UserNotFoundException):
        await sql_user_repo.delete_by_telegram_id(telegram_id=user.telegram_id)
