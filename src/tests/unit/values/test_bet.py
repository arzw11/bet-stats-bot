import pytest
from faker import Faker

from domain.exceptions.base import FloatExpectedException
from domain.exceptions.bet import RatioTooSmallException
from domain.values.bet import Ratio


def test_create_ratio(faker: Faker):
    value = round(faker.pyfloat(min_value=1, max_value=100, right_digits=2), 2)
    ratio = Ratio(value=value)

    assert isinstance(ratio, Ratio)
    assert ratio.as_generic_type() == value


def test_ratio_not_a_float():
    invalid_values = ["string", None, 5, [], {}]

    for val in invalid_values:
        with pytest.raises(FloatExpectedException):
            Ratio(value=val)


def test_ratio_too_small(faker: Faker):
    value = round(faker.pyfloat(min_value=-100, max_value=0, right_digits=2), 2)
    with pytest.raises(RatioTooSmallException) as exc_info:
        Ratio(value=value)
    assert str(value) in exc_info.value.message


def test_ratio_too_many_decimals():
    value = 1.123
    with pytest.raises(ValueError):
        Ratio(value=value)
