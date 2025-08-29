from dataclasses import dataclass

from domain.entities.base import BaseEntity
from domain.values.base import (
    Float,
    Integer,
    IntegerWOL,
)


@dataclass
class Stat(BaseEntity):
    wins: Integer
    loses: Integer
    sum_of_bets: IntegerWOL
    net_profit: IntegerWOL
    roi: Float
    win_rate: Float
    avg_ratio: Float
