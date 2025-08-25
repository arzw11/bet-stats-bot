import copy

import pytest
from faker import Faker

from domain.entities.bet import (
    Bet,
    Outcome,
)
from domain.exceptions.bet import (
    BetExistException,
    BetNotFoundException,
)
from domain.values.base import (
    Integer,
    OID,
)
from domain.values.bet import Ratio
from infra.repositories.bet.base import BaseBetRepository
from service.commands.bet import (
    AddBetCommand,
    DeleteBetByIDCommand,
    GetBetByIDCommand,
    GetListBetByEventIDCommand,
    UpdateBetByIDCommand,
)
from service.mediator.base import Mediator


@pytest.mark.asyncio
async def test_add_bet_command_success(
    bet: Bet,
    bet_repository: BaseBetRepository,
    mediator: Mediator,
):
    command = AddBetCommand(bet=bet)
    await mediator.handle_command(command=command)

    result: Bet = bet_repository._bets[0]

    assert isinstance(result, Bet), f"{result=}"
    assert result == bet, f"{result=}"


@pytest.mark.asyncio
async def test_add_bet_command_fail(
    bet: Bet,
    bet_repository: BaseBetRepository,
    mediator: Mediator,
):
    command = AddBetCommand(bet=bet)
    bet_repository._bets.append(bet)

    with pytest.raises(BetExistException):
        await mediator.handle_command(command=command)


@pytest.mark.asyncio
async def test_get_bet_by_id_command_success(
    bet: Bet,
    bet_repository: BaseBetRepository,
    mediator: Mediator,
):
    bet_repository._bets.append(bet)
    command = GetBetByIDCommand(id=bet.oid)

    result: list[Bet] = await mediator.handle_command(command=command)

    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], Bet), f"{result=}"
    assert result[0] == bet, f"{result=}"


@pytest.mark.asyncio
async def test_get_bet_by_id_command_fail(
    bet: Bet,
    mediator: Mediator,
):
    command = GetBetByIDCommand(id=bet.oid)

    with pytest.raises(BetNotFoundException):
        await mediator.handle_command(command=command)


@pytest.mark.asyncio
async def test_get_list_bet_by_event_id_command_success(
    bet_repository: BaseBetRepository,
    mediator: Mediator,
    faker: Faker,
):
    event_id = OID.create()
    quantity = faker.random_int(min=1, max=10)
    command = GetListBetByEventIDCommand(event_id=event_id)

    for i in range(quantity):
        bet_repository._bets.append(
            Bet(
                    event_id=event_id,
                    amount=Integer(faker.random_int(min=1)),
                    ratio=Ratio(round(faker.pyfloat(min_value=1, max_value=100, right_digits=2), 2)),
                    outcome=Outcome.WIN,
            ),
        )

    result: list[list[Bet]] = await mediator.handle_command(command=command)
    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0][0], Bet), f"{result=}"
    assert len(result[0]) == quantity, f"{result=}"


@pytest.mark.asyncio
async def test_get_list_bet_by_event_id_command_fail(
    mediator: Mediator,
):
    event_id = OID.create()
    command = GetListBetByEventIDCommand(event_id=event_id)

    result: list[list] = await mediator.handle_command(command=command)
    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], list), f"{result=}"
    assert not result[0], f"{result=}"


@pytest.mark.asyncio
async def test_update_bet_by_id_command_success(
    bet: Bet,
    bet_repository: BaseBetRepository,
    mediator: Mediator,
    faker: Faker,
):
    bet_repository._bets.append(bet)

    copy_bet = copy.deepcopy(bet)
    copy_bet.amount = Integer(faker.random_int(min=1))

    command = UpdateBetByIDCommand(
        id=bet.oid,
        bet=copy_bet,
    )

    result: list[Bet] = await mediator.handle_command(command=command)

    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], Bet), f"{result=}"
    assert result[0] == bet, f"{result}"
    assert result[0].amount == copy_bet.amount, f"{result=}"
    assert result[0].amount != bet.amount, f"{result=}"


@pytest.mark.asyncio
async def test_update_bet_by_id_command_fail(
    bet: Bet,
    mediator: Mediator,
):
    command = UpdateBetByIDCommand(
        id=bet.oid,
        bet=bet,
    )

    with pytest.raises(BetNotFoundException):
        await mediator.handle_command(command=command)


@pytest.mark.asyncio
async def test_delete_bet_by_id_command_success(
    bet: Bet,
    bet_repository: BaseBetRepository,
    mediator: Mediator,
):
    bet_repository._bets.append(bet)
    quantity = len(bet_repository._bets)
    command = DeleteBetByIDCommand(id=bet.oid)

    result: list[Bet] = await mediator.handle_command(command=command)

    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], Bet), f"{result=}"
    assert result[0] == bet, f"{result=}"
    assert quantity != len(bet_repository._bets), f"{bet_repository._bets}"


@pytest.mark.asyncio
async def test_delete_bet_by_id_command_fail(
    bet: Bet,
    mediator: Mediator,
):
    command = DeleteBetByIDCommand(id=bet.oid)

    with pytest.raises(BetNotFoundException):
        await mediator.handle_command(command=command)
