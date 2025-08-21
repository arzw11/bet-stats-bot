from faker import Faker

from domain.entities.event import Event
from domain.values.base import (
    Integer,
    OID,
)
from domain.values.event import Title


def test_create_event(faker: Faker):
    title = Title(faker.text(max_nb_chars=64))
    deposit = Integer(faker.random_int(min=1))
    user_id = OID.create()
    event = Event(
        title=title,
        user_id=user_id,
        deposit=deposit,
    )
    assert event.title == title, f"{event=}"
    assert event.deposit == deposit, f"{event=}"

    event1 = Event(
        title=title,
        user_id=user_id,
        deposit=deposit,
    )
    assert event != event1, f"{event1=}"
