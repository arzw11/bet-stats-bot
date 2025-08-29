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
from service.uow.base import AbstractUnitOfWork


@pytest.mark.asyncio
async def test_event_repository_add_success(
    event: Event,
    uow: AbstractUnitOfWork,
):
    async with uow:
        await uow.event_repository.add(event=event)

    result: Event = uow.event_repository._events[0]
    assert len(uow.event_repository._events) == 1, f"{uow.event_repository._events=}"
    assert result == event, f"{result=}"
    assert uow.committed, f"{uow.committed=}"


@pytest.mark.asyncio
async def test_event_repository_add_fail(
    event: Event,
    uow: AbstractUnitOfWork,
):

    with pytest.raises(EventExistException):
        async with uow:
            uow.event_repository._events.append(event)
            await uow.event_repository.add(event=event)


@pytest.mark.asyncio
async def test_event_repository_get_by_id_success(
    event: Event,
    uow: AbstractUnitOfWork,
):
    async with uow:
        uow.event_repository._events.append(event)
        result: Event = await uow.event_repository.get_by_id(id=event.oid)

    assert isinstance(result, Event), f"{result=}"
    assert result == event, f"{result=}"
    assert result.user_id == event.user_id, f"{result=}"
    assert uow.committed, f"{uow.committed=}"


@pytest.mark.asyncio
async def test_event_repository_get_by_id_fail(
    event: Event,
    uow: AbstractUnitOfWork,
):
    with pytest.raises(EventNotFoundException):
        await uow.event_repository.get_by_id(id=event.oid)


@pytest.mark.asyncio
async def test_event_repository_get_list_by_user_id_success(
    uow: AbstractUnitOfWork,
    faker: Faker,
):
    events = []
    user_id = OID.create()
    quantity = faker.random_int(min=1, max=10)
    async with uow:
        for i in range(quantity):
            events.append(
                Event(
                        title=Title(faker.text(max_nb_chars=64)),
                        user_id=user_id,
                        deposit=Integer(faker.random_int(min=1, max=10000)),
                ),
            )

        uow.event_repository._events.extend(events)
        result: list[Event] = await uow.event_repository.get_list_by_user_id(user_id=user_id)
    assert isinstance(result, list), f"{result=}"
    assert len(result) == quantity, f"{result=}"


@pytest.mark.asyncio
async def test_event_repository_get_list_by_user_id_fail(
    uow: AbstractUnitOfWork,
):
    async with uow:
        result: list = await uow.event_repository.get_list_by_user_id(user_id=OID.create())
    assert isinstance(result, list)
    assert not result, f"{result=}"


@pytest.mark.asyncio
async def test_event_repository_update_by_id_success(
    event: Event,
    uow: AbstractUnitOfWork,
    faker: Faker,
):
    deposit = Integer(faker.random_int(min=1))
    copy_event = copy.deepcopy(event)
    copy_event.deposit = deposit

    async with uow:
        uow.event_repository._events.append(event)
        result: Event = await uow.event_repository.update_by_id(
            id=event.oid,
            event=copy_event,
        )

    assert isinstance(result, Event), f"{result=}"
    assert result == event, f"{result=}"
    assert result.deposit != event.deposit, f"{result=}"
    assert result.deposit == deposit, f"{result=}"
    assert uow.committed, f"{uow.committed=}"


@pytest.mark.asyncio
async def test_event_repository_update_by_id_fail(
    event: Event,
    uow: AbstractUnitOfWork,
):
    with pytest.raises(EventNotFoundException):
        async with uow:
            await uow.event_repository.update_by_id(
                id=event.oid,
                event=event,
            )


@pytest.mark.asyncio
async def test_event_repository_delete_by_id_success(
    event: Event,
    uow: AbstractUnitOfWork,
):
    async with uow:
        uow.event_repository._events.append(event)
        result: Event = await uow.event_repository.delete_by_id(id=event.oid)
    assert len(uow.event_repository._events) == 0, f"{result=}"
    assert isinstance(result, Event), f"{result=}"
    assert result == event, f"{result=}"
    assert uow.committed, f"{uow.committed=}"


@pytest.mark.asyncio
async def test_event_repository_delete_by_id_fail(
    event: Event,
    uow: AbstractUnitOfWork,
):
    with pytest.raises(EventNotFoundException):
        async with uow:
            await uow.event_repository.delete_by_id(id=event.oid)
