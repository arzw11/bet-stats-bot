import copy

import pytest
from faker import Faker

from domain.entities.user import User
from domain.exceptions.user import (
    UserExistException,
    UserNotFoundException,
)
from domain.values.user import TelegramID
from service.uow.base import AbstractUnitOfWork


@pytest.mark.asyncio
async def test_user_repository_add_success(
    user: User,
    uow: AbstractUnitOfWork,
):
    async with uow:
        await uow.user_repository.add(user=user)
    result: User = uow.user_repository._users[0]

    assert len(uow.user_repository._users) == 1, f"{uow.user_repository._users=}"
    assert result == user, f"{result=}"
    assert uow.committed, f"{uow.committed=}"


@pytest.mark.asyncio
async def test_user_repository_add_fail(
    user: User,
    uow: AbstractUnitOfWork,
):
    with pytest.raises(UserExistException):
        async with uow:
            uow.user_repository._users.append(user)
            await uow.user_repository.add(user=user)


@pytest.mark.asyncio
async def test_user_repository_get_by_telegram_id_success(
    user: User,
    uow: AbstractUnitOfWork,
):
    async with uow:
        uow.user_repository._users.append(user)
        result: User = await uow.user_repository.get_by_telegram_id(telegram_id=user.telegram_id)

    assert result == user, f"{result=}"
    assert result.telegram_id == user.telegram_id, f"{result=}"
    assert result.username == user.username, f"{result=}"
    assert uow.committed, f"{uow.committed}"


@pytest.mark.asyncio
async def test_user_repository_get_by_telegram_id_fail(
    user: User,
    uow: AbstractUnitOfWork,
):
    with pytest.raises(UserNotFoundException):
        async with uow:
            await uow.user_repository.get_by_telegram_id(telegram_id=user.telegram_id)


@pytest.mark.asyncio
async def test_user_repository_update_by_telegram_id_success(
    user: User,
    uow: AbstractUnitOfWork,
    faker: Faker,
):
    telegram_id = TelegramID(faker.random_int(min=1, max=10000))
    copy_user = copy.deepcopy(user)
    copy_user.telegram_id = telegram_id

    async with uow:
        uow.user_repository._users.append(user)
        result: User = await uow.user_repository.update_by_telegram_id(
            telegram_id=user.telegram_id,
            user=copy_user,
        )

    assert result == copy_user, f"{result=}"
    assert result.telegram_id != user.telegram_id, f"{result=}"
    assert uow.committed, f"{uow.committed}"


@pytest.mark.asyncio
async def test_user_repository_update_by_telegram_id_fail(
    user: User,
    uow: AbstractUnitOfWork,
):
    with pytest.raises(UserNotFoundException):
        async with uow:
            await uow.user_repository.update_by_telegram_id(
                telegram_id=user.telegram_id,
                user=user,
            )


@pytest.mark.asyncio
async def test_user_repository_delete_by_telegram_id_success(
    user: User,
    uow: AbstractUnitOfWork,
):
    async with uow:
        uow.user_repository._users.append(user)
        result: User = await uow.user_repository.delete_by_telegram_id(user.telegram_id)

    assert len(uow.user_repository._users) == 0, f"{uow.user_repository._users}"
    assert result == user, f"{result=}"
    assert uow.committed, f"{uow.committed}"


@pytest.mark.asyncio
async def test_user_repository_delete_by_telegram_id_fail(
    user: User,
    uow: AbstractUnitOfWork,
):
    with pytest.raises(UserNotFoundException):
        async with uow:
            await uow.user_repository.delete_by_telegram_id(telegram_id=user.telegram_id)
