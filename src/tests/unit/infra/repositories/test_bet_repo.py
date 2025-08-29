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
from service.uow.base import AbstractUnitOfWork


@pytest.mark.asyncio
async def test_bet_repository_add_success(
    bet: Bet,
    uow: AbstractUnitOfWork,
):
    async with uow:
        await uow.bet_repository.add(bet=bet)
        result: Bet = uow.bet_repository._bets[0]

    assert len(uow.bet_repository._bets) == 1, f"{uow.bet_repository._bets=}"
    assert result == bet, f"{result=}"
    assert uow.committed, f"{uow.committed=}"


@pytest.mark.asyncio
async def test_bet_repository_add_fail(
    bet: Bet,
    uow: AbstractUnitOfWork,
):

    with pytest.raises(BetExistException):
        async with uow:
            uow.bet_repository._bets.append(bet)
            await uow.bet_repository.add(bet=bet)


@pytest.mark.asyncio
async def test_bet_repository_get_by_id_success(
    bet: Bet,
    uow: AbstractUnitOfWork,
):
    async with uow:
        uow.bet_repository._bets.append(bet)
        result: Bet = await uow.bet_repository.get_by_id(id=bet.oid)

    assert isinstance(result, Bet), f"{result=}"
    assert result == bet, f"{result=}"
    assert uow.committed, f"{uow.committed=}"


@pytest.mark.asyncio
async def test_bet_repository_get_by_id_fail(
    bet: Bet,
    uow: AbstractUnitOfWork,
):
    with pytest.raises(BetNotFoundException):
        async with uow:
            await uow.bet_repository.get_by_id(id=bet.oid)


@pytest.mark.asyncio
async def test_bet_repository_get_list_by_event_id_success(
    uow: AbstractUnitOfWork,
    faker: Faker,
):
    bets = []
    event_id = OID.create()
    quantity = faker.random_int(min=1, max=10)

    async with uow:
        for i in range(quantity):
            bets.append(
                Bet(
                    event_id=event_id,
                    amount=Integer(faker.random_int(min=1)),
                    ratio=Ratio(round(faker.pyfloat(min_value=1, max_value=100, right_digits=2), 2)),
                    outcome=Outcome.REFUND,
                ),
            )
        uow.bet_repository._bets.extend(bets)
        result: list[Bet] = await uow.bet_repository.get_list_by_event_id(event_id=event_id)

    assert isinstance(result, list), f"{result=}"
    assert len(result) == quantity, f"{result=}"
    assert uow.committed, f"{uow.committed=}"


@pytest.mark.asyncio
async def test_bet_repository_get_list_by_event_id_fail(
    uow: AbstractUnitOfWork,
):
    async with uow:
        result: list = await uow.bet_repository.get_list_by_event_id(event_id=OID.create())

    assert isinstance(result, list), f"{result=}"
    assert not result, f"{result=}"


@pytest.mark.asyncio
async def test_bet_repository_update_by_id_success(
    bet: Bet,
    uow: AbstractUnitOfWork,
    faker: Faker,
):
    amount = Integer(faker.random_int(min=1))
    copy_bet = copy.deepcopy(bet)
    copy_bet.amount = amount

    async with uow:
        uow.bet_repository._bets.append(bet)
        result: Bet = await uow.bet_repository.update_by_id(
            id=bet.oid,
            bet=copy_bet,
        )

    assert isinstance(result, Bet), f"{result=}"
    assert result == bet, f"{result=}"
    assert result.amount != bet.amount, f"{result=}"
    assert result.amount == amount, f"{result=}"
    assert uow.committed, f"{uow.committed=}"


@pytest.mark.asyncio
async def test_bet_repository_update_by_id_fail(
    bet: Bet,
    uow: AbstractUnitOfWork,
):
    with pytest.raises(BetNotFoundException):
        async with uow:
            await uow.bet_repository.update_by_id(
                id=bet.oid,
                bet=bet,
            )


@pytest.mark.asyncio
async def test_bet_repository_delete_by_id_success(
    bet: Bet,
    uow: AbstractUnitOfWork,
):
    async with uow:
        uow.bet_repository._bets.append(bet)
        result: Bet = await uow.bet_repository.delete_by_id(id=bet.oid)

    assert len(uow.bet_repository._bets) == 0, f"{uow.bet_repository._bets=}"
    assert isinstance(result, Bet), f"{result=}"


@pytest.mark.asyncio
async def test_bet_repository_delete_by_id_fail(
    bet: Bet,
    uow: AbstractUnitOfWork,
):
    with pytest.raises(BetNotFoundException):
        async with uow:
            await uow.bet_repository.delete_by_id(id=bet.oid)
