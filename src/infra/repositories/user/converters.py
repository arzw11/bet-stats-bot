from domain.entities.user import User as UserEntity
from infra.orm.models import User as ORMUser
from infra.repositories.event.converters import (
    convert_event_from_entity_to_model,
    convert_event_from_model_to_entity,
)


def convert_user_from_model_to_entity(user: ORMUser) -> UserEntity:
    return UserEntity(
        oid=user.id,
        username=user.username,
        telegram_id=user.telegram_id,
        events=[
            convert_event_from_model_to_entity(event)
            for event in getattr(user, "events", [])
        ],
    )


def convert_user_from_entity_to_model(user: UserEntity) -> ORMUser:
    return ORMUser(
        id=user.oid,
        username=user.username,
        telegram_id=user.telegram_id,
        events=[
            convert_event_from_entity_to_model(event)
            for event in getattr(user, "events", [])
        ],
    )


def convert_user_from_entity_to_dict_wo_oid(user: UserEntity) -> dict:
    return {
        "username": user.username,
        "telegram_id": user.telegram_id,
    }
