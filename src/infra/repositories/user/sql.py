from dataclasses import dataclass

from sqlalchemy import (
    select,
    update,
)
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from domain.entities.user import User as UserEntity
from domain.exceptions.user import (
    UserExistException,
    UserNotFoundException,
)
from domain.values.user import TelegramID
from infra.orm.models import User as ORMUser
from infra.repositories.user.base import BaseUserRepository
from infra.repositories.user.converters import (
    convert_user_from_entity_to_dict_wo_oid,
    convert_user_from_entity_to_model,
    convert_user_from_model_to_entity,
)


@dataclass
class SQLUserRepository(BaseUserRepository):
    _session: AsyncSession

    async def add(self, user: UserEntity):
        try:
            self._session.add(convert_user_from_entity_to_model(user))
            await self._session.commit()
        except IntegrityError:
            await self._session.rollback()
            raise UserExistException(user.telegram_id.as_generic_type())

    async def get_by_telegram_id(self, telegram_id: TelegramID) -> UserEntity:
        stmt = select(ORMUser).options(selectinload(ORMUser.events)).where(ORMUser.telegram_id == telegram_id)
        result = await self._session.execute(stmt)
        orm_user = result.scalar_one_or_none()
        if orm_user:
            return convert_user_from_model_to_entity(orm_user)

        raise UserNotFoundException(telegram_id.as_generic_type())

    async def update_by_telegram_id(self, telegram_id: TelegramID, user: UserEntity) -> UserEntity:
        user_dict = convert_user_from_entity_to_dict_wo_oid(user)
        stmt = update(ORMUser).where(ORMUser.telegram_id == telegram_id).values(**user_dict)
        try:
            result = await self._session.execute(stmt)
            if result.rowcount == 0:
                raise UserNotFoundException(telegram_id.as_generic_type())
            await self._session.commit()

        except IntegrityError:
            await self._session.rollback()
            raise UserNotFoundException(telegram_id.as_generic_type())

        else:
            return await self.get_by_telegram_id(telegram_id=user.telegram_id)

    async def delete_by_telegram_id(self, telegram_id: TelegramID) -> UserEntity:
        stmt = select(ORMUser).where(ORMUser.telegram_id == telegram_id)
        result = await self._session.execute(stmt)
        orm_user = result.scalar_one_or_none()

        if not orm_user:
            raise UserNotFoundException(telegram_id.as_generic_type())

        await self._session.delete(orm_user)
        await self._session.commit()

        return convert_user_from_model_to_entity(orm_user)
