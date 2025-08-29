from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    AsyncSession,
)

import pytest

from service.uow.sql_uow import SqlAlchemyUnitOfWork
from tests.conftest import *  # noqa


@pytest.fixture()
def sql_uow(session_factory: async_sessionmaker[AsyncSession]) -> SqlAlchemyUnitOfWork:
    return SqlAlchemyUnitOfWork(
        session_factory=session_factory,
    )
