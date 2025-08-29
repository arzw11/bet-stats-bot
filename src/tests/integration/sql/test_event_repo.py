import copy

import pytest
from faker import Faker

from domain.entities.event import Event
from domain.exceptions.event import (
    EventExistException,
    EventNotFoundException,
)
from domain.values.base import (
    Integer,
    OID,
)
from domain.values.event import Title
from service.uow.sql_uow import SqlAlchemyUnitOfWork


@pytest.mark.asyncio
async def test_sql_event_repo_add_and_get_by_id_success(
    event: Event,
    sql_uow: SqlAlchemyUnitOfWork,
):
    async with sql_uow:
        await sql_uow.event_repository.add(event=event)
        result: Event = await sql_uow.event_repository.get_by_id(id=event.oid)

    assert isinstance(result, Event), f"{result=}"


@pytest.mark.asyncio
async def test_sql_event_repo_add_fail(
    event: Event,
    sql_uow: SqlAlchemyUnitOfWork,
):
    async with sql_uow:
        await sql_uow.event_repository.add(event=event)

    with pytest.raises(EventExistException):
        async with sql_uow:
            await sql_uow.event_repository.add(event=event)


@pytest.mark.asyncio
async def test_sql_event_repo_get_by_id_fail(
    event: Event,
    sql_uow: SqlAlchemyUnitOfWork,
):
    with pytest.raises(EventNotFoundException):
        async with sql_uow:
            await sql_uow.event_repository.get_by_id(id=event.oid)


@pytest.mark.asyncio
async def test_sql_event_repo_get_list_by_user_id_success(
    sql_uow: SqlAlchemyUnitOfWork,
    faker: Faker,
):
    user_id = OID.create()
    quantity = faker.random_int(min=1, max=10)
    async with sql_uow:
        for i in range(quantity):
            await sql_uow.event_repository.add(
                event=Event(
                        title=Title(faker.text(max_nb_chars=64)),
                        user_id=user_id,
                        deposit=Integer(faker.random_int(min=1)),
                ),
            )
        result: list[Event] = await sql_uow.event_repository.get_list_by_user_id(user_id=user_id)

    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], Event), f"{result=}"
    assert len(result) == quantity, f"{result=}"


@pytest.mark.asyncio
async def test_sql_event_repo_get_list_by_user_id_fail(
    sql_uow: SqlAlchemyUnitOfWork,
):
    user_id = OID.create()
    async with sql_uow:
        result: list = await sql_uow.event_repository.get_list_by_user_id(user_id=user_id)

    assert isinstance(result, list), f"{result=}"
    assert not result, f"{result=}"


@pytest.mark.asyncio
async def test_sql_event_repo_update_by_id_success(
    event: Event,
    sql_uow: SqlAlchemyUnitOfWork,
    faker: Faker,
):
    copy_event = copy.deepcopy(event)
    copy_event.title = Title(faker.text(max_nb_chars=64))

    async with sql_uow:
        await sql_uow.event_repository.add(event=event)
        result: Event = await sql_uow.event_repository.update_by_id(
            id=event.oid,
            event=copy_event,
        )

    assert isinstance(result, Event), f"{result=}"
    assert result.title == copy_event.title, f"{result=}"
    assert result.title != event.title, f"{result=}"


@pytest.mark.asyncio
async def test_sql_event_repo_update_by_id_fail(
    event: Event,
    sql_uow: SqlAlchemyUnitOfWork,
):
    user_id = OID.create()
    event.user_id = user_id

    with pytest.raises(EventNotFoundException):
        async with sql_uow:
            await sql_uow.event_repository.update_by_id(
                id=event.oid,
                event=event,
            )


@pytest.mark.asyncio
async def test_sql_event_repo_delete_by_id_success(
    event: Event,
    sql_uow: SqlAlchemyUnitOfWork,
):
    async with sql_uow:
        await sql_uow.event_repository.add(event=event)

        result: Event = await sql_uow.event_repository.delete_by_id(id=event.oid)

    assert isinstance(result, Event), f"{result=}"
    assert result == event, f"{result=}"


@pytest.mark.asyncio
async def test_sql_event_repo_delete_by_id_fail(
    event: Event,
    sql_uow: SqlAlchemyUnitOfWork,
):
    with pytest.raises(EventNotFoundException):
        async with sql_uow:
            await sql_uow.event_repository.delete_by_id(id=event.oid)
