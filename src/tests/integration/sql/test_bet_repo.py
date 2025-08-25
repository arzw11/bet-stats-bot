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
from infra.repositories.bet.sql import SQLBetRepository


@pytest.mark.asyncio
async def test_bet_repo_add_and_get_by_id_success(
    bet: Bet,
    sql_bet_repo: SQLBetRepository,
):
    await sql_bet_repo.add(bet=bet)
    result: Bet = await sql_bet_repo.get_by_id(id=bet.oid)

    assert isinstance(result, Bet), f"{result=}"
    assert result == bet, f"{result=}"


@pytest.mark.asyncio
async def test_bet_repo_add_fail(
    bet: Bet,
    sql_bet_repo: SQLBetRepository,
):
    await sql_bet_repo.add(bet=bet)

    with pytest.raises(BetExistException):
        await sql_bet_repo.add(bet=bet)


@pytest.mark.asyncio
async def test_bet_repo_get_by_id_fail(
    bet: Bet,
    sql_bet_repo: SQLBetRepository,
):
    with pytest.raises(BetNotFoundException):
        await sql_bet_repo.get_by_id(id=bet.oid)


@pytest.mark.asyncio
async def test_bet_repo_get_list_by_event_id_success(
    sql_bet_repo: SQLBetRepository,
    faker: Faker,
):
    event_id = OID.create()
    quantity = faker.random_int(min=1, max=10)

    for i in range(quantity):
        await sql_bet_repo.add(
            bet=Bet(
                    event_id=event_id,
                    amount=Integer(faker.random_int(min=1)),
                    ratio=Ratio(round(faker.pyfloat(min_value=1, max_value=100, right_digits=2), 2)),
                    outcome=Outcome.WIN,
            ),
        )

    result: list[Bet] = await sql_bet_repo.get_list_by_event_id(event_id=event_id)
    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], Bet), f"{result=}"
    assert len(result) == quantity, f"{result=}"


@pytest.mark.asyncio
async def test_bet_repo_get_list_by_event_id_fail(
    sql_bet_repo: SQLBetRepository,
):
    event_id = OID.create()
    result: list = await sql_bet_repo.get_list_by_event_id(event_id=event_id)

    assert isinstance(result, list), f"{result=}"
    assert not result, f"{result=}"


@pytest.mark.asyncio
async def test_bet_repo_update_by_id_success(
    bet: Bet,
    sql_bet_repo: SQLBetRepository,
    faker: Faker,
):
    await sql_bet_repo.add(bet=bet)
    copy_bet = copy.deepcopy(bet)
    copy_bet.amount = Integer(faker.random_int(min=1))

    result: Bet = await sql_bet_repo.update_by_id(
        id=bet.oid,
        bet=copy_bet,
    )

    assert isinstance(result, Bet), f"{result=}"
    assert result == bet, f"{result=}"
    assert result.amount == copy_bet.amount, f"{result=}"
    assert result.amount != bet.amount, f"{result=}"


@pytest.mark.asyncio
async def test_bet_repo_update_by_id_fail(
    bet: Bet,
    sql_bet_repo: SQLBetRepository,
):
    with pytest.raises(BetNotFoundException):
        await sql_bet_repo.update_by_id(
            id=bet.oid,
            bet=bet,
        )


@pytest.mark.asyncio
async def test_bet_repo_delete_id_success(
    bet: Bet,
    sql_bet_repo: SQLBetRepository,
):
    await sql_bet_repo.add(bet=bet)
    result: Bet = await sql_bet_repo.delete_by_id(id=bet.oid)

    assert isinstance(result, Bet), f"{result=}"
    assert result == bet, f"{result=}"


@pytest.mark.asyncio
async def test_bet_repo_delete_id_fail(
    bet: Bet,
    sql_bet_repo: SQLBetRepository,
):
    with pytest.raises(BetNotFoundException):
        await sql_bet_repo.delete_by_id(id=bet.oid)
