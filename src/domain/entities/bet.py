from dataclasses import dataclass
from enum import Enum

from domain.entities.base import BaseEntity
from domain.values.base import Integer
from domain.values.bet import Ratio


class Outcome(Enum):
    WIN = "win"
    LOSS = "loss"
    REFUND = "refund"


@dataclass
class Bet(BaseEntity):
    amount: Integer
    ratio: Ratio
    outcome: Outcome
