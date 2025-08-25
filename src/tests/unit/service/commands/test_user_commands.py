import pytest

from domain.entities.user import User
from domain.exceptions.user import (
    UserExistException,
    UserNotFoundException,
)
from infra.repositories.user.base import BaseUserRepository
from service.commands.user import (
    AddUserCommand,
    GetUserByTelegramIDCommand,
)
from service.mediator.base import Mediator


@pytest.mark.asyncio
async def test_add_user_command_success(
    user: User,
    user_repository: BaseUserRepository,
    mediator: Mediator,
):
    command = AddUserCommand(user=user)
    await mediator.handle_command(command=command)

    result: User = user_repository._users[0]
    assert isinstance(result, User), f"{result=}"
    assert result == user, f"{result=}"


@pytest.mark.asyncio
async def test_add_user_command_fail(
    user: User,
    user_repository: BaseUserRepository,
    mediator: Mediator,
):
    command = AddUserCommand(user=user)
    user_repository._users.append(user)
    with pytest.raises(UserExistException):
        await mediator.handle_command(command=command)


@pytest.mark.asyncio
async def test_get_user_by_telegram_id_command_success(
    user: User,
    user_repository: BaseUserRepository,
    mediator: Mediator,
):
    command = GetUserByTelegramIDCommand(telegram_id=user.telegram_id)
    user_repository._users.append(user)

    result: list[User] = await mediator.handle_command(command=command)
    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], User), f"{result=}"
    assert result[0] == user, f"{result=}"


@pytest.mark.asyncio
async def test_get_user_by_telegram_id_command_fail(
    user: User,
    mediator: Mediator,
):
    command = GetUserByTelegramIDCommand(telegram_id=user.telegram_id)
    with pytest.raises(UserNotFoundException):
        await mediator.handle_command(command=command)
