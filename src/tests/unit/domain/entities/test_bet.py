from faker import Faker

from domain.entities.bet import (
    Bet,
    Outcome,
)
from domain.values.base import (
    Integer,
    OID,
)
from domain.values.bet import Ratio


def test_create_bet(faker: Faker):
    amount = Integer(faker.random_int(min=1))
    ratio = Ratio(round(faker.pyfloat(min_value=1, max_value=100, right_digits=2), 2))
    outcome = Outcome.WIN

    bet = Bet(
        event_id=OID.create(),
        amount=amount,
        ratio=ratio,
        outcome=outcome,
    )
    assert bet.amount == amount, f"{bet=}"
    assert bet.ratio == ratio, f"{bet=}"
    assert bet.outcome == outcome, f"{bet=}"
