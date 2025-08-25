from domain.entities.bet import Bet as BetEntity
from infra.orm.models import Bet as ORMBet


def convert_bet_from_model_to_entity(bet: ORMBet) -> BetEntity:
    return BetEntity(
        oid=bet.id,
        event_id=bet.event_id,
        amount=bet.amount,
        ratio=bet.ratio,
        outcome=bet.outcome,
    )


def convert_bet_from_entity_to_model(bet: BetEntity) -> ORMBet:
    return ORMBet(
        id=bet.oid,
        event_id=bet.event_id,
        amount=bet.amount,
        ratio=bet.ratio,
        outcome=bet.outcome,
    )


def convert_bet_from_entity_to_dict_wo_oid(bet: BetEntity) -> dict:
    return {
        "event_id": bet.event_id,
        "amount": bet.amount,
        "ratio": bet.ratio,
        "outcome": bet.outcome,
    }
