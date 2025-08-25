from dataclasses import (
    dataclass,
    field,
)

from domain.entities.base import BaseEntity
from domain.entities.bet import Bet
from domain.values.base import (
    Integer,
    OID,
)
from domain.values.event import Title


@dataclass(eq=False)
class Event(BaseEntity):
    title: Title
    user_id: OID
    deposit: Integer
    bets: list[Bet] = field(
        default_factory=list,
        kw_only=True,
    )

    def add_bet(self, bet: Bet):
        self.bets.append(Bet)
