from sqlalchemy.ext.asyncio import AsyncSession

import pytest

from infra.repositories.bet.sql import SQLBetRepository
from infra.repositories.event.sql import SQLEventRepository
from infra.repositories.user.sql import SQLUserRepository
from tests.conftest import *  # noqa


@pytest.fixture()
def sql_user_repo(session: AsyncSession) -> SQLUserRepository:
    return SQLUserRepository(
        _session=session,
    )


@pytest.fixture()
def sql_event_repo(session: AsyncSession) -> SQLEventRepository:
    return SQLEventRepository(
        _session=session,
    )


@pytest.fixture()
def sql_bet_repo(session: AsyncSession) -> SQLBetRepository:
    return SQLBetRepository(
        _session=session,
    )
