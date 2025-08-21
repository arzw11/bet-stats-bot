from dataclasses import (
    dataclass,
    field,
)

from domain.entities.bet import Bet
from domain.exceptions.bet import (
    BetExistException,
    BetNotFoundException,
)
from domain.values.base import OID
from infra.repositories.bet.base import BaseBetRepository


@dataclass
class MemoryBetRepository(BaseBetRepository):
    _bets: list[Bet] = field(
        default_factory=list,
        kw_only=True,
    )

    async def add(self, bet: Bet):
        if any(existing_bet == bet for existing_bet in self._bets):
            raise BetExistException(bet.oid.as_generic_type())

        self._bets.append(bet)

    async def get_by_id(self, id: OID) -> Bet: # noqa
        try:
            return next(bet for bet in self._bets if bet.oid == id)

        except StopIteration:
            raise BetNotFoundException(id.as_generic_type())

    async def get_list_by_event_id(self, event_id: OID) -> list[Bet]:
        result = []
        for bet in self._bets:
            if bet.event_id == event_id:
                result.append(bet)

        return result

    async def update_by_id(self, id: OID, bet: Bet) -> Bet: # noqa
        for index, existing_bet in enumerate(self._bets):
            if existing_bet.oid == id:
                self._bets.pop(index)
                self._bets.append(bet)
                return bet

        raise BetNotFoundException(id.as_generic_type())

    async def delete_by_id(self, id: OID) -> Bet: # noqa
        for index, existing_bet in enumerate(self._bets):
            if existing_bet.oid == id:
                return self._bets.pop(index)

        raise BetNotFoundException(id.as_generic_type())
