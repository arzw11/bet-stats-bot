from faker import Faker

from domain.entities.event import Event
from domain.values.base import Integer
from domain.values.event import Title


def test_create_event(faker: Faker):
    title = Title(faker.text(max_nb_chars=64))
    deposit = Integer(faker.random_int(min=1))

    event = Event(
        title=title,
        deposit=deposit,
    )
    assert event.title == title, f"{event=}"
    assert event.deposit == deposit, f"{event=}"

    event1 = Event(
        title=title,
        deposit=Integer(faker.random_int(min=1)),
    )
    assert event == event1, f"{event1=}"
