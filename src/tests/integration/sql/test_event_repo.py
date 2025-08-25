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
from infra.repositories.event.sql import SQLEventRepository


@pytest.mark.asyncio
async def test_sql_event_repo_add_and_get_by_id_success(
    event: Event,
    sql_event_repo: SQLEventRepository,
):
    await sql_event_repo.add(event=event)

    result: Event = await sql_event_repo.get_by_id(id=event.oid)

    assert isinstance(result, Event), f"{result=}"


@pytest.mark.asyncio
async def test_sql_event_repo_add_fail(
    event: Event,
    sql_event_repo: SQLEventRepository,
):
    await sql_event_repo.add(event=event)

    with pytest.raises(EventExistException):
        await sql_event_repo.add(event=event)


@pytest.mark.asyncio
async def test_sql_event_repo_get_by_id_fail(
    event: Event,
    sql_event_repo: SQLEventRepository,
):
    with pytest.raises(EventNotFoundException):
        await sql_event_repo.get_by_id(id=event.oid)


@pytest.mark.asyncio
async def test_sql_event_repo_get_list_by_user_id_success(
    sql_event_repo: SQLEventRepository,
    faker: Faker,
):
    user_id = OID.create()
    quantity = faker.random_int(min=1, max=10)

    for i in range(quantity):
        await sql_event_repo.add(
            event=Event(
                    title=Title(faker.text(max_nb_chars=64)),
                    user_id=user_id,
                    deposit=Integer(faker.random_int(min=1)),
            ),
        )

    result: list[Event] = await sql_event_repo.get_list_by_user_id(user_id=user_id)
    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], Event), f"{result=}"
    assert len(result) == quantity, f"{result=}"


@pytest.mark.asyncio
async def test_sql_event_repo_get_list_by_user_id_fail(
    sql_event_repo: SQLEventRepository,
):
    user_id = OID.create()
    result: list = await sql_event_repo.get_list_by_user_id(user_id=user_id)

    assert isinstance(result, list), f"{result=}"
    assert not result, f"{result=}"


@pytest.mark.asyncio
async def test_sql_event_repo_update_by_id_success(
    event: Event,
    sql_event_repo: SQLEventRepository,
    faker: Faker,
):
    await sql_event_repo.add(event=event)
    copy_event = copy.deepcopy(event)
    copy_event.title = Title(faker.text(max_nb_chars=64))

    result: Event = await sql_event_repo.update_by_id(
        id=event.oid,
        event=copy_event,
    )

    assert isinstance(result, Event), f"{result=}"
    assert result.title == copy_event.title, f"{result=}"
    assert result.title != event.title, f"{result=}"


@pytest.mark.asyncio
async def test_sql_event_repo_update_by_id_fail(
    event: Event,
    sql_event_repo: SQLEventRepository,
):
    user_id = OID.create()
    event.user_id = user_id

    with pytest.raises(EventNotFoundException):
        await sql_event_repo.update_by_id(
            id=event.oid,
            event=event,
        )


@pytest.mark.asyncio
async def test_sql_event_repo_delete_by_id_success(
    event: Event,
    sql_event_repo: SQLEventRepository,
):
    await sql_event_repo.add(event=event)

    result: Event = await sql_event_repo.delete_by_id(id=event.oid)
    assert isinstance(result, Event), f"{result=}"
    assert result == event, f"{result=}"


@pytest.mark.asyncio
async def test_sql_event_repo_delete_by_id_fail(
    event: Event,
    sql_event_repo: SQLEventRepository,
):
    with pytest.raises(EventNotFoundException):
        await sql_event_repo.delete_by_id(id=event.oid)
