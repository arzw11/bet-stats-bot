from aiogram.fsm.state import (
    State,
    StatesGroup,
)


class Main(StatesGroup):
    MAIN = State()


class Event(StatesGroup):
    MAIN = State()
    TITLE = State()
    DEPOSIT = State()
    ADDITION = State()
    LIST = State()
    EVENT = State()
    EDIT = State()
    DELETE = State()


class Bet(StatesGroup):
    AMOUNT = State()
    RATIO = State()
    OUTCOME = State()
    ADDITION = State()
    LIST = State()
    BET = State()
    EDIT = State()
    DELETE = State()


class Stat(StatesGroup):
    MAIN = State()
