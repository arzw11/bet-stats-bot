from domain.exceptions.base import (
    FloatExpectedException,
    NegativeValueException,
    NotAnIntegerException,
)
from domain.exceptions.bet import RatioTooSmallException
from domain.values.base import Integer
from domain.values.bet import Ratio


def validate_amount(text: str) -> Integer:
    try:
        amount = Integer(int(text))

    except NotAnIntegerException as error:
        raise ValueError(error.message)

    except NegativeValueException as error:
        raise ValueError(error.message)

    else:
        return amount


def validate_ratio(text: str) -> Ratio:
    try:
        ratio = Ratio(float(text))

    except RatioTooSmallException as error:
        raise ValueError(error.message)

    except FloatExpectedException as error:
        raise ValueError(error.message)

    else:
        return ratio
