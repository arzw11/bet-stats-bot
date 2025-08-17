import pytest
from faker import Faker

from domain.exceptions.base import EmptyTextException
from domain.exceptions.event import TitleTooLongException
from domain.values.event import Title


def test_create_title(faker: Faker):
    text = faker.text(max_nb_chars=64)
    title = Title(value=text)

    assert title.value == text, f"{title=}"
    assert title.as_generic_type() == text, f"{title=}"


def test_empty_title():
    with pytest.raises(EmptyTextException):
        Title(value="")


def test_title_too_long(faker: Faker):
    with pytest.raises(TitleTooLongException):
        Title(value=faker.text(max_nb_chars=1000))
