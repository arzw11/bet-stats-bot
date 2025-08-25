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
from service.commands.event import (
    AddEventCommand,
    DeleteEventByIDCommand,
    GetEventByIDCommand,
    GetListEventByUserIDCommand,
    UpdateEventByIDCommand,
)
from service.mediator.base import Mediator


@pytest.mark.asyncio
async def test_add_event_command_success(
    event: Event,
    event_repository: BaseEventRepository,
    mediator: Mediator,
):
    command = AddEventCommand(event=event)
    await mediator.handle_command(command=command)

    result: Event = event_repository._events[0]
    assert isinstance(result, Event), f"{result=}"
    assert result == event, f"{result=}"


@pytest.mark.asyncio
async def test_add_event_command_fail(
    event: Event,
    event_repository: BaseEventRepository,
    mediator: Mediator,
):
    command = AddEventCommand(event=event)
    event_repository._events.append(event)

    with pytest.raises(EventExistException):
        await mediator.handle_command(command=command)


@pytest.mark.asyncio
async def test_get_event_by_id_command_success(
    event: Event,
    event_repository: BaseEventRepository,
    mediator: Mediator,
):
    command = GetEventByIDCommand(id=event.oid)
    event_repository._events.append(event)

    result: list[Event] = await mediator.handle_command(command=command)
    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], Event), f"{result=}"
    assert result[0] == event, f"{result=}"


@pytest.mark.asyncio
async def test_get_event_by_id_command_fail(
    event: Event,
    mediator: Mediator,
):
    command = GetEventByIDCommand(id=event.oid)

    with pytest.raises(EventNotFoundException):
        await mediator.handle_command(command=command)


@pytest.mark.asyncio
async def test_get_list_event_by_user_id_command_success(
    event_repository: BaseEventRepository,
    mediator: Mediator,
    faker: Faker,
):
    quantity = faker.random_int(min=1, max=10)
    user_id = OID.create()
    command = GetListEventByUserIDCommand(user_id=user_id)

    for i in range(quantity):
        event_repository._events.append(
            Event(
                    title=Title(faker.text(max_nb_chars=64)),
                    user_id=user_id,
                    deposit=Integer(faker.random_int(min=1)),
            ),
        )

    result: list[list[Event]] = await mediator.handle_command(command=command)

    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], list), f"{result=}"
    assert isinstance(result[0][0], Event), f"{result=}"
    assert len(result[0]) == quantity, f"{result=}"


@pytest.mark.asyncio
async def test_get_list_event_by_user_id_command_fail(
    mediator: Mediator,
):
    user_id = OID.create()
    command = GetListEventByUserIDCommand(user_id=user_id)

    result: list[list] = await mediator.handle_command(command=command)

    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], list), f"{result=}"
    assert not result[0], f"{result=}"


@pytest.mark.asyncio
async def test_update_event_by_id_command_success(
    event: Event,
    event_repository: BaseEventRepository,
    mediator: Mediator,
    faker: Faker,
):
    event_repository._events.append(event)

    copy_event = copy.deepcopy(event)
    copy_event.title = Title(faker.text(max_nb_chars=64))

    command = UpdateEventByIDCommand(
        id=event.oid,
        event=copy_event,
    )

    result: list[Event] = await mediator.handle_command(command=command)
    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], Event), f"{result=}"
    assert result[0] == event, f"{result=}"
    assert result[0].title == copy_event.title, f"{result=}"
    assert result[0].title != event.title, f"{result=}"


@pytest.mark.asyncio
async def test_update_event_by_id_command_fail(
    event: Event,
    mediator: Mediator,
):
    command = UpdateEventByIDCommand(
        id=event.oid,
        event=event,
    )
    with pytest.raises(EventNotFoundException):
        await mediator.handle_command(command=command)


@pytest.mark.asyncio
async def test_delete_event_by_id_command_success(
    event: Event,
    event_repository: BaseEventRepository,
    mediator: Mediator,
):
    event_repository._events.append(event)
    quantity = len(event_repository._events)
    command = DeleteEventByIDCommand(id=event.oid)

    result: list[Event] = await mediator.handle_command(command=command)

    assert isinstance(result, list), f"{result=}"
    assert isinstance(result[0], Event), f"{result=}"
    assert quantity != len(event_repository._events), f"{event_repository._events}"
    assert result[0] == event, f"{result=}"


@pytest.mark.asyncio
async def test_delete_event_by_id_command_fail(
    event: Event,
    mediator: Mediator,
):
    command = DeleteEventByIDCommand(id=event.oid)

    with pytest.raises(EventNotFoundException):
        await mediator.handle_command(command=command)
