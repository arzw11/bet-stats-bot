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
from infra.repositories.event.base import BaseEventRepository


@pytest.mark.asyncio
async def test_event_repository_add_success(
    event: Event,
    event_repository: BaseEventRepository,
):
    await event_repository.add(event=event)

    result: Event = event_repository._events[0]
    assert len(event_repository._events) == 1, f"{event_repository._events=}"
    assert result == event, f"{result=}"


@pytest.mark.asyncio
async def test_event_repository_add_fail(
    event: Event,
    event_repository: BaseEventRepository,
):
    event_repository._events.append(event)

    with pytest.raises(EventExistException):
        await event_repository.add(event=event)


@pytest.mark.asyncio
async def test_event_repository_get_by_id_success(
    event: Event,
    event_repository: BaseEventRepository,
):
    event_repository._events.append(event)
    result: Event = await event_repository.get_by_id(id=event.oid)

    assert isinstance(result, Event), f"{result=}"
    assert result == event, f"{result=}"
    assert result.user_id == event.user_id, f"{result=}"


@pytest.mark.asyncio
async def test_event_repository_get_by_id_fail(
    event: Event,
    event_repository: BaseEventRepository,
):
    with pytest.raises(EventNotFoundException):
        await event_repository.get_by_id(id=event.oid)


@pytest.mark.asyncio
async def test_event_repository_get_list_by_user_id_success(
    event_repository: BaseEventRepository,
    faker: Faker,
):
    events = []
    user_id = OID.create()
    quantity = faker.random_int(min=1, max=10)
    for i in range(quantity):
        events.append(
            Event(
                    title=Title(faker.text(max_nb_chars=64)),
                    user_id=user_id,
                    deposit=Integer(faker.random_int(min=1, max=10000)),
            ),
        )

    event_repository._events.extend(events)
    result: list[Event] = await event_repository.get_list_by_user_id(user_id=user_id)
    assert isinstance(result, list), f"{result=}"
    assert len(result) == quantity, f"{result=}"


@pytest.mark.asyncio
async def test_event_repository_get_list_by_user_id_fail(
    event_repository: BaseEventRepository,
):
    result: list = await event_repository.get_list_by_user_id(user_id=OID.create())
    assert isinstance(result, list)
    assert not result, f"{result=}"


@pytest.mark.asyncio
async def test_event_repository_update_by_id_success(
    event: Event,
    event_repository: BaseEventRepository,
    faker: Faker,
):
    event_repository._events.append(event)
    deposit = Integer(faker.random_int(min=1))
    copy_event = copy.deepcopy(event)
    copy_event.deposit = deposit

    result: Event = await event_repository.update_by_id(
        id=event.oid,
        event=copy_event,
    )

    assert isinstance(result, Event), f"{result=}"
    assert result == event, f"{result=}"
    assert result.deposit != event.deposit, f"{result=}"
    assert result.deposit == deposit, f"{result=}"


@pytest.mark.asyncio
async def test_event_repository_update_by_id_fail(
    event: Event,
    event_repository: BaseEventRepository,
):
    with pytest.raises(EventNotFoundException):
        await event_repository.update_by_id(
            id=event.oid,
            event=event,
        )


@pytest.mark.asyncio
async def test_event_repository_delete_by_id_success(
    event: Event,
    event_repository: BaseEventRepository,
):
    event_repository._events.append(event)
    result: Event = await event_repository.delete_by_id(id=event.oid)
    assert len(event_repository._events) == 0, f"{result=}"
    assert isinstance(result, Event), f"{result=}"
    assert result == event, f"{result=}"


@pytest.mark.asyncio
async def test_event_repository_delete_by_id_fail(
    event: Event,
    event_repository: BaseEventRepository,
):
    with pytest.raises(EventNotFoundException):
        await event_repository.delete_by_id(id=event.oid)
