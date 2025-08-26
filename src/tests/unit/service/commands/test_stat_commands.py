import pytest

from domain.entities.bet import Bet
from domain.entities.event import Event
from domain.entities.stats import Stat
from infra.repositories.bet.base import BaseBetRepository
from infra.repositories.event.base import BaseEventRepository
from service.commands.stats import (
    GetAllTimeStatCommand,
    GetEventStatCommand,
)
from service.mediator.base import Mediator


@pytest.mark.asyncio
async def test_get_event_stat_command_success(
    bet: Bet,
    event: Event,
    bet_repository: BaseBetRepository,
    event_repository: BaseEventRepository,
    mediator: Mediator,
):
    bet.event_id = event.oid
    bet_repository._bets.append(bet)
    event_repository._events.append(event)

    command = GetEventStatCommand(event_id=event.oid)

    result: list[Stat] = await mediator.handle_command(command=command)
    stat: Stat = result[0]

    assert isinstance(stat, Stat)
    assert stat.wins.as_generic_type() >= 0
    assert stat.loses.as_generic_type() >= 0
    assert stat.net_profit.as_generic_type() >= 0
    assert 0 <= stat.roi.as_generic_type() <= 1000
    assert stat.avg_ratio.as_generic_type() >= 1


@pytest.mark.asyncio
async def test_get_all_time_stat_command_success(
    bet: Bet,
    event: Event,
    bet_repository: BaseBetRepository,
    event_repository: BaseEventRepository,
    mediator: Mediator,
):
    bet.event_id = event.oid
    bet_repository._bets.append(bet)
    event_repository._events.append(event)

    command = GetAllTimeStatCommand(user_id=event.user_id)

    result: list[Stat] = await mediator.handle_command(command=command)
    stat: Stat = result[0]

    assert isinstance(stat, Stat)
