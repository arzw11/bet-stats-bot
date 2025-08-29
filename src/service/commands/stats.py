from dataclasses import dataclass
from decimal import (
    Decimal,
    ROUND_HALF_UP,
)

from domain.entities.bet import Bet
from domain.entities.event import Event
from domain.entities.stats import Stat
from domain.values.base import (
    Float,
    Integer,
    IntegerWOL,
    OID,
)
from service.commands.base import (
    BaseCommand,
    CommandHandler,
)
from service.mediator.base import Mediator
from service.uow.base import AbstractUnitOfWork


@dataclass(frozen=True)
class GetEventStatCommand(BaseCommand):
    event_id: OID


@dataclass(frozen=True)
class GetAllTimeStatCommand(BaseCommand):
    user_id: OID


@dataclass(frozen=True)
class GetEventStatCommandHandler(CommandHandler[GetEventStatCommand, Stat]):
    unit_of_work: AbstractUnitOfWork

    async def handle(self, command: GetEventStatCommand) -> Stat:
        wins = 0
        loses = 0
        total_ratio = Decimal("0")
        total_bets = Decimal("0")

        async with self.unit_of_work:
            event: Event = await self.unit_of_work.event_repository.get_by_id(id=command.event_id)
            bets: list[Bet] = await self.unit_of_work.bet_repository.get_list_by_event_id(event_id=command.event_id)
        net_profit = Decimal(str(event.deposit.as_generic_type()))

        for bet in bets:
            profit: int = bet.profit
            stake = Decimal(str(bet.amount.as_generic_type()))
            ratio = Decimal(str(bet.ratio.as_generic_type()))

            total_bets += stake
            total_ratio += ratio

            if profit > 0:
                wins += 1
            elif profit < 0:
                loses += 1

            net_profit += Decimal(profit)

        quantity = len(bets)

        profit = net_profit - Decimal(str(event.deposit.as_generic_type()))
        roi = (profit / total_bets * 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) if total_bets > 0 else Decimal("0") # noqa
        win_rate = (Decimal(wins) / quantity * 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) if quantity > 0 else Decimal("0") # noqa
        avg_ratio = (total_ratio / quantity).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) if quantity > 0 else Decimal("0") # noqa

        return Stat(
            wins=Integer(wins),
            loses=Integer(loses),
            sum_of_bets=IntegerWOL(int(total_bets)),
            net_profit=IntegerWOL(int(profit)),
            roi=Float(float(roi)),
            win_rate=Float(float(win_rate)),
            avg_ratio=Float(float(avg_ratio)),
        )


@dataclass(frozen=True)
class GetAllTimeStatCommandHandler(CommandHandler[GetAllTimeStatCommand, Stat]):
    unit_of_work: AbstractUnitOfWork
    mediator: Mediator

    async def handle(self, command: GetAllTimeStatCommand) -> Stat:
        wins = 0
        loses = 0
        total_ratio = Decimal("0")
        total_stake = Decimal("0")
        net_profit = Decimal("0")
        quantity = 0
        async with self.unit_of_work:
            events: list[Event] = await self.unit_of_work.event_repository.get_list_by_user_id(user_id=command.user_id)

        for event in events:
            command_event = GetEventStatCommand(event_id=event.oid)
            list_stat: list[Stat] = await self.mediator.handle_command(command=command_event)
            event_stat: Stat = list_stat[0]

            wins_count = Decimal(event_stat.wins.as_generic_type())
            loses_count = Decimal(event_stat.loses.as_generic_type())
            avg_ratio = Decimal(str(event_stat.avg_ratio.as_generic_type()))
            net_profit += Decimal(event_stat.net_profit.as_generic_type())

            wins += int(wins_count)
            loses += int(loses_count)
            total_stake += event_stat.sum_of_bets.as_generic_type()
            total_ratio += avg_ratio * (wins_count + loses_count)
            quantity += int(wins_count + loses_count)

        roi = (net_profit / total_stake * 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) if total_stake > 0 else Decimal("0") # noqa
        win_rate = (Decimal(wins) / quantity * 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) if quantity > 0 else Decimal("0") # noqa
        avg_ratio_final = (total_ratio / quantity).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) if quantity > 0 else Decimal("0") # noqa

        return Stat(
            wins=Integer(wins),
            loses=Integer(loses),
            sum_of_bets=IntegerWOL(int(total_stake)),
            net_profit=IntegerWOL(int(net_profit)),
            roi=Float(float(roi)),
            win_rate=Float(float(win_rate)),
            avg_ratio=Float(float(avg_ratio_final)),
        )
