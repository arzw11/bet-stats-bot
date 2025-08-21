import pytest
from faker import Faker

from domain.exceptions.base import (
    NegativeValueException,
    NotAnIntegerException,
)
from domain.values.base import Integer


def test_create_integer(faker: Faker):
    value = faker.random_int(min=1)
    integer_vo = Integer(value=value)

    assert integer_vo.value == value, f"{integer_vo=}"
    assert integer_vo.as_generic_type() == value, f"{integer_vo=}"


def test_integer_not_an_int():
    not_int_values = ["string", 3.14, None, [], {}]

    for value in not_int_values:
        with pytest.raises(NotAnIntegerException):
            Integer(value=value)


def test_integer_negative(faker: Faker):
    with pytest.raises(NegativeValueException):
        Integer(faker.random_int(min=-1000, max=-1))
