from dataclasses import (
    dataclass,
    field,
)

from domain.entities.base import BaseEntity
from domain.entities.bet import Bet
from domain.values.base import Integer
from domain.values.event import Title


@dataclass
class Event(BaseEntity):
    title: Title
    deposit: Integer
    bets: list[Bet] = field(
        default_factory=list,
        kw_only=True,
    )

    def __hash__(self) -> int:
        return hash(self.title)

    def __eq__(self, __value: "Event") -> bool:
        return self.title == __value.title

    def add_bet(self, bet: Bet):
        self.bets.append(Bet)
