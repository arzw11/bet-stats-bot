import copy

import pytest
from faker import Faker

from domain.entities.user import User
from domain.exceptions.user import (
    UserExistException,
    UserNotFoundException,
)
from domain.values.user import TelegramID
from service.uow.sql_uow import SqlAlchemyUnitOfWork


@pytest.mark.asyncio
async def test_sql_user_repository_add_and_get_by_telegram_id_success(
    user: User,
    sql_uow: SqlAlchemyUnitOfWork,
):
    async with sql_uow:
        await sql_uow.user_repository.add(user=user)
        result: User = await sql_uow.user_repository.get_by_telegram_id(telegram_id=user.telegram_id)

    assert isinstance(user, User), f"{result=}"
    assert result == user, f"{result=}"


@pytest.mark.asyncio
async def test_sql_user_repository_add_fail(
    user: User,
    sql_uow: SqlAlchemyUnitOfWork,
):
    async with sql_uow:
        await sql_uow.user_repository.add(user=user)
    with pytest.raises(UserExistException):
        async with sql_uow:
            await sql_uow.user_repository.add(user=user)


@pytest.mark.asyncio
async def test_sql_user_repository_get_by_telegram_id_fail(
    user: User,
    sql_uow: SqlAlchemyUnitOfWork,
):
    with pytest.raises(UserNotFoundException):
        async with sql_uow:
            await sql_uow.user_repository.get_by_telegram_id(telegram_id=user.telegram_id)


@pytest.mark.asyncio
async def test_sql_user_repository_update_by_telegram_id_success(
    user: User,
    sql_uow: SqlAlchemyUnitOfWork,
    faker: Faker,
):
    copy_user = copy.deepcopy(user)
    copy_user.telegram_id = TelegramID(faker.random_int(min=1))

    async with sql_uow:
        await sql_uow.user_repository.add(user=user)
        result: User = await sql_uow.user_repository.update_by_telegram_id(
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
    sql_uow: SqlAlchemyUnitOfWork,
):
    with pytest.raises(UserNotFoundException):
        async with sql_uow:
            await sql_uow.user_repository.update_by_telegram_id(
                telegram_id=user.telegram_id,
                user=user,
            )


@pytest.mark.asyncio
async def test_sql_user_repository_delete_by_telegram_id_success(
    user: User,
    sql_uow: SqlAlchemyUnitOfWork,
):
    async with sql_uow:
        await sql_uow.user_repository.add(user=user)
        result: User = await sql_uow.user_repository.delete_by_telegram_id(telegram_id=user.telegram_id)

    assert isinstance(result, User), f"{result=}"
    assert result == user, f"{result=}"


@pytest.mark.asyncio
async def test_sql_user_repository_delete_by_telegram_id_fail(
    user: User,
    sql_uow: SqlAlchemyUnitOfWork,
):
    with pytest.raises(UserNotFoundException):
        async with sql_uow:
            await sql_uow.user_repository.delete_by_telegram_id(telegram_id=user.telegram_id)
