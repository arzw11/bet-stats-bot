from dataclasses import dataclass
from decimal import (
    Decimal,
    ROUND_HALF_UP,
)
from enum import Enum

from domain.entities.base import BaseEntity
from domain.values.base import (
    Integer,
    OID,
)
from domain.values.bet import Ratio


class Outcome(Enum):
    WIN = "win"
    LOSS = "loss"
    REFUND = "refund"


@dataclass(eq=False)
class Bet(BaseEntity):
    event_id: OID
    amount: Integer
    ratio: Ratio
    outcome: Outcome

    @property
    def profit(self) -> int:
        amount = Decimal(str(self.amount.as_generic_type()))
        ratio = Decimal(str(self.ratio.as_generic_type()))

        if self.outcome == Outcome.WIN:
            raw_profit = amount * ratio - amount
            profit = raw_profit.quantize(Decimal("1"), rounding=ROUND_HALF_UP)
            return int(profit)

        elif self.outcome == Outcome.REFUND:
            return 0

        else:
            return -int(amount)
