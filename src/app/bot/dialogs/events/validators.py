from domain.exceptions.base import (
    EmptyTextException,
    NegativeValueException,
    NotAnIntegerException,
)
from domain.exceptions.event import TitleTooLongException
from domain.values.base import Integer
from domain.values.event import Title


def validate_title(text: str) -> Title:
    try:
        title = Title(text)

    except EmptyTextException as error:
        raise ValueError(error.message)

    except TitleTooLongException as error:
        raise ValueError(error.message)

    else:
        return title


def validate_deposit(text: str) -> Integer:
    try:
        deposit = Integer(int(text))

    except NotAnIntegerException as error:
        raise ValueError(error.message)

    except NegativeValueException as error:
        raise ValueError(error.message)

    else:
        return deposit
