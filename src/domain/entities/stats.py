from dataclasses import dataclass

from domain.entities.base import BaseEntity
from domain.values.base import Integer
from domain.values.bet import Ratio


@dataclass
class Stat(BaseEntity):
    wins: Integer
    loses: Integer
    net_profit: Integer
    roi: Ratio
    win_rate: Ratio
    avg_ratio: Ratio
