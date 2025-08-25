from dataclasses import dataclass

from sqlalchemy import (
    select,
    update,
)
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from domain.entities.bet import Bet as BetEntity
from domain.exceptions.bet import (
    BetExistException,
    BetNotFoundException,
)
from domain.values.base import OID
from infra.orm.models import Bet as ORMBet
from infra.repositories.bet.base import BaseBetRepository
from infra.repositories.bet.converters import (
    convert_bet_from_entity_to_dict_wo_oid,
    convert_bet_from_entity_to_model,
    convert_bet_from_model_to_entity,
)


@dataclass
class SQLBetRepository(BaseBetRepository):
    _session: AsyncSession

    async def add(self, bet: BetEntity):
        try:
            self._session.add(convert_bet_from_entity_to_model(bet))
            await self._session.commit()
        except IntegrityError:
            await self._session.rollback()
            raise BetExistException(bet.oid.as_generic_type())

    async def get_by_id(self, id: OID) -> BetEntity: # noqa
        stmt = select(ORMBet).where(ORMBet.id == id)
        result = await self._session.execute(stmt)
        orm_bet = result.scalar_one_or_none()

        if orm_bet:
            return convert_bet_from_model_to_entity(orm_bet)

        raise BetNotFoundException(id.as_generic_type())

    async def get_list_by_event_id(self, event_id: OID) -> list[BetEntity]:
        stmt = select(ORMBet).where(ORMBet.event_id == event_id)
        result = await self._session.execute(stmt)
        orm_bets = result.scalars().all()

        return [convert_bet_from_model_to_entity(bet) for bet in orm_bets]

    async def update_by_id(self, id: OID, bet: BetEntity) -> BetEntity: # noqa
        bet_dict = convert_bet_from_entity_to_dict_wo_oid(bet)
        stmt = update(ORMBet).where(ORMBet.id == id).values(**bet_dict)

        try:
            result = await self._session.execute(stmt)
            if result.rowcount == 0:
                raise BetNotFoundException(id.as_generic_type())

            await self._session.commit()

        except IntegrityError:
            await self._session.rollback()
            raise BetNotFoundException(id.as_generic_type())

        else:
            return await self.get_by_id(bet.oid)

    async def delete_by_id(self, id: OID) -> BetEntity: # noqa
        stmt = select(ORMBet).where(ORMBet.id == id)
        result = await self._session.execute(stmt)
        orm_bet = result.scalar_one_or_none()

        if not orm_bet:
            raise BetNotFoundException(id.as_generic_type())

        await self._session.delete(orm_bet)
        await self._session.commit()

        return convert_bet_from_model_to_entity(orm_bet)
