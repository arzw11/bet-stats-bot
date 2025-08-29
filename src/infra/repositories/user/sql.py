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

from domain.entities.user import User as UserEntity
from domain.exceptions.user import UserNotFoundException
from domain.values.user import TelegramID
from infra.orm.models import (
    Event as ORMEvent,
    User as ORMUser,
)
from infra.repositories.user.base import BaseUserRepository
from infra.repositories.user.converters import (
    convert_user_from_entity_to_dict_wo_oid,
    convert_user_from_entity_to_model,
    convert_user_from_model_to_entity,
)


@dataclass
class SQLUserRepository(BaseUserRepository):
    _session: AsyncSession
    _last_added_user: Optional[UserEntity] = field(default=None, init=False)

    async def add(self, user: UserEntity):
        self._session.add(convert_user_from_entity_to_model(user))
        self._last_added_user = user

    async def get_by_telegram_id(self, telegram_id: TelegramID) -> UserEntity:
        stmt = (
            select(ORMUser)
            .options(selectinload(ORMUser.events).selectinload(ORMEvent.bets))
            .where(ORMUser.telegram_id == telegram_id)
        )
        result = await self._session.execute(stmt)
        orm_user = result.scalar_one_or_none()
        if orm_user:
            return convert_user_from_model_to_entity(orm_user)

        raise UserNotFoundException(telegram_id.as_generic_type())

    async def update_by_telegram_id(self, telegram_id: TelegramID, user: UserEntity) -> UserEntity:
        user_dict = convert_user_from_entity_to_dict_wo_oid(user)
        stmt = update(ORMUser).where(ORMUser.telegram_id == telegram_id).values(**user_dict)
        result = await self._session.execute(stmt)
        if result.rowcount == 0:
            raise UserNotFoundException(telegram_id.as_generic_type())

        return await self.get_by_telegram_id(telegram_id=user.telegram_id)

    async def delete_by_telegram_id(self, telegram_id: TelegramID) -> UserEntity:
        stmt = select(ORMUser).options(selectinload(ORMUser.events)).where(ORMUser.telegram_id == telegram_id)
        result = await self._session.execute(stmt)
        orm_user = result.scalar_one_or_none()

        if not orm_user:
            raise UserNotFoundException(telegram_id.as_generic_type())

        await self._session.delete(orm_user)

        return convert_user_from_model_to_entity(orm_user)
