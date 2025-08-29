from dataclasses import (
    dataclass,
    field,
)
from typing import Optional

from sqlalchemy import (
    select,
    update,
)
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from domain.entities.event import Event as EventEntity
from domain.exceptions.event import EventNotFoundException
from domain.values.base import OID
from infra.orm.models import Event as ORMEvent
from infra.repositories.event.base import BaseEventRepository
from infra.repositories.event.converters import (
    convert_event_from_entity_to_model,
    convert_event_from_model_to_entity,
    convet_event_from_entity_to_dict_wo_oid,
)


@dataclass
class SQLEventRepository(BaseEventRepository):
    _session: AsyncSession
    _last_added_event: Optional[EventEntity] = field(default=None, init=False)

    async def add(self, event: EventEntity):
        self._session.add(convert_event_from_entity_to_model(event))
        self._last_added_event = event

    async def get_by_id(self, id: OID) -> EventEntity: # noqa
        stmt = select(ORMEvent).options(selectinload(ORMEvent.bets)).where(ORMEvent.id == id)
        result = await self._session.execute(stmt)
        orm_event = result.scalar_one_or_none()

        if orm_event:
            return convert_event_from_model_to_entity(orm_event)

        raise EventNotFoundException(id.as_generic_type())

    async def get_list_by_user_id(self, user_id: OID) -> list[EventEntity]: # noqa
        stmt = (
            select(ORMEvent)
            .options(selectinload(ORMEvent.bets))
            .where(ORMEvent.user_id == user_id)
        )
        result = await self._session.execute(stmt)
        orm_events = result.scalars().all()

        return [convert_event_from_model_to_entity(event) for event in orm_events]

    async def update_by_id(self, id: OID, event: EventEntity) -> EventEntity: # noqa
        event_dict = convet_event_from_entity_to_dict_wo_oid(event)
        stmt = update(ORMEvent).where(ORMEvent.id == id).values(**event_dict)

        result = await self._session.execute(stmt)
        if result.rowcount == 0:
            raise EventNotFoundException(id.as_generic_type())

        return await self.get_by_id(id=event.oid)

    async def delete_by_id(self, id: OID) -> EventEntity: # noqa
        stmt = select(ORMEvent).options(selectinload(ORMEvent.bets)).where(ORMEvent.id == id)
        result = await self._session.execute(stmt)
        orm_event = result.scalar_one_or_none()

        if not orm_event:
            raise EventNotFoundException(id.as_generic_type())

        await self._session.delete(orm_event)
        return convert_event_from_model_to_entity(orm_event)
