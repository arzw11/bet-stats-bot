from dataclasses import (
    dataclass,
    field,
)
from typing import (
    Optional,
    Union,
)

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    AsyncSession,
)

from domain.entities.bet import Bet as BetEntity
from domain.entities.event import Event as EventEntity
from domain.entities.user import User as UserEntity
from domain.exceptions.bet import BetExistException
from domain.exceptions.event import EventExistException
from domain.exceptions.user import UserExistException
from domain.values.base import OID
from infra.repositories.bet.sql import SQLBetRepository
from infra.repositories.event.sql import SQLEventRepository
from infra.repositories.user.sql import SQLUserRepository
from service.uow.base import AbstractUnitOfWork


@dataclass
class SqlAlchemyUnitOfWork(AbstractUnitOfWork):
    session_factory: async_sessionmaker[AsyncSession]
    _session: Optional[AsyncSession] = field(default=None, init=False)

    async def __aenter__(self):
        self._session = self.session_factory()
        self.user_repository = SQLUserRepository(_session=self._session)
        self.event_repository = SQLEventRepository(_session=self._session)
        self.bet_repository = SQLBetRepository(_session=self._session)

        return await super().__aenter__()

    async def __aexit__(self, *args):
        try:
            await super().__aexit__(*args)
        finally:
            if self._session is not None:
                await self._session.close()
                self._session = None
                self.user_repository = None
                self.event_repository = None
                self.bet_repository = None

    async def commit(self):
        if self._session is None:
            raise RuntimeError("Session is closed")
        try:
            await self._session.commit()
        except IntegrityError as error:
            await self._session.rollback()
            message = error.args[0]

            if "user.telegram_id" in message:
                user: UserEntity = getattr(self.user_repository, "_last_added_user", None)
                telegram_id: Union[OID, str] = user.telegram_id.as_generic_type() if user else "unknown"
                raise UserExistException(text=telegram_id)
            if "event.id" in message:
                event: EventEntity = getattr(self.event_repository, "_last_added_event", None)
                event_id: Union[OID, str] = event.oid.as_generic_type() if event else "unknown"
                raise EventExistException(text=event_id)
            if "bet.id" in message:
                bet: BetEntity = getattr(self.bet_repository, "_last_added_bet", None)
                bet_id: Union[OID, str] = bet.oid.as_generic_type() if bet else "unknown"
                raise BetExistException(text=bet_id)

    async def rollback(self):
        if self._session is None:
            raise RuntimeError("Session is closed")
        await self._session.rollback()
