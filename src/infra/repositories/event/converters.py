from domain.entities.event import Event as EventEntity
from infra.orm.models import Event as ORMEvent
from infra.repositories.bet.converters import (
    convert_bet_from_entity_to_model,
    convert_bet_from_model_to_entity,
)


def convert_event_from_model_to_entity(event: ORMEvent) -> EventEntity:
    return EventEntity(
        oid=event.id,
        title=event.title,
        user_id=event.user_id,
        deposit=event.deposit,
        bets=[
            convert_bet_from_model_to_entity(bet)
            for bet in getattr(event, "bets", [])
        ],
    )


def convert_event_from_entity_to_model(event: EventEntity) -> ORMEvent:
    return ORMEvent(
        id=event.oid,
        title=event.title,
        user_id=event.user_id,
        deposit=event.deposit,
        bets=[
            convert_bet_from_entity_to_model(bet)
            for bet in getattr(event, "bets", [])
        ],
    )


def convet_event_from_entity_to_dict_wo_oid(event: EventEntity) -> dict:
    return {
        "title": event.title,
        "user_id": event.user_id,
        "deposit": event.deposit,
    }
