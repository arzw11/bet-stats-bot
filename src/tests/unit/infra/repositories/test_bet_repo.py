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


@pytest.mark.asyncio
async def test_bet_repository_add_success(
    bet: Bet,
    bet_repository: BaseBetRepository,
):
    await bet_repository.add(bet=bet)
    result: Bet = bet_repository._bets[0]

    assert len(bet_repository._bets) == 1, f"{bet_repository._bets=}"
    assert result == bet, f"{result=}"


@pytest.mark.asyncio
async def test_bet_repository_add_fail(
    bet: Bet,
    bet_repository: BaseBetRepository,
):
    bet_repository._bets.append(bet)

    with pytest.raises(BetExistException):
        await bet_repository.add(bet=bet)


@pytest.mark.asyncio
async def test_bet_repository_get_by_id_success(
    bet: Bet,
    bet_repository: BaseBetRepository,
):
    bet_repository._bets.append(bet)
    result: Bet = await bet_repository.get_by_id(id=bet.oid)

    assert isinstance(result, Bet), f"{result=}"
    assert result == bet, f"{result=}"


@pytest.mark.asyncio
async def test_bet_repository_get_by_id_fail(
    bet: Bet,
    bet_repository: BaseBetRepository,
):
    with pytest.raises(BetNotFoundException):
        await bet_repository.get_by_id(id=bet.oid)


@pytest.mark.asyncio
async def test_bet_repository_get_list_by_event_id_success(
    bet_repository: BaseBetRepository,
    faker: Faker,
):
    bets = []
    event_id = OID.create()
    quantity = faker.random_int(min=1, max=10)

    for i in range(quantity):
        bets.append(
            Bet(
                event_id=event_id,
                amount=Integer(faker.random_int(min=1)),
                ratio=Ratio(round(faker.pyfloat(min_value=1, max_value=100, right_digits=2), 2)),
                outcome=Outcome.REFUND,
            ),
        )
    bet_repository._bets.extend(bets)

    result: list[Bet] = await bet_repository.get_list_by_event_id(event_id=event_id)
    assert isinstance(result, list), f"{result=}"
    assert len(result) == quantity, f"{result=}"


@pytest.mark.asyncio
async def test_bet_repository_get_list_by_event_id_fail(
    bet_repository: BaseBetRepository,
):
    result: list = await bet_repository.get_list_by_event_id(event_id=OID.create())

    assert isinstance(result, list), f"{result=}"
    assert not result, f"{result=}"


@pytest.mark.asyncio
async def test_bet_repository_update_by_id_success(
    bet: Bet,
    bet_repository: BaseBetRepository,
    faker: Faker,
):
    bet_repository._bets.append(bet)
    amount = Integer(faker.random_int(min=1))
    copy_bet = copy.deepcopy(bet)
    copy_bet.amount = amount

    result: Bet = await bet_repository.update_by_id(
        id=bet.oid,
        bet=copy_bet,
    )

    assert isinstance(result, Bet), f"{result=}"
    assert result != bet, f"{result=}"
    assert result.amount != bet.amount, f"{result=}"
    assert result.amount == amount, f"{result=}"


@pytest.mark.asyncio
async def test_bet_repository_update_by_id_fail(
    bet: Bet,
    bet_repository: BaseBetRepository,
):
    with pytest.raises(BetNotFoundException):
        await bet_repository.update_by_id(
            id=bet.oid,
            bet=bet,
        )


@pytest.mark.asyncio
async def test_bet_repository_delete_by_id_success(
    bet: Bet,
    bet_repository: BaseBetRepository,
):
    bet_repository._bets.append(bet)
    result: Bet = await bet_repository.delete_by_id(id=bet.oid)

    assert len(bet_repository._bets) == 0, f"{bet_repository._bets=}"
    assert isinstance(result, Bet), f"{result=}"


@pytest.mark.asyncio
async def test_bet_repository_delete_by_id_fail(
    bet: Bet,
    bet_repository: BaseBetRepository,
):
    with pytest.raises(BetNotFoundException):
        await bet_repository.delete_by_id(id=bet.oid)
