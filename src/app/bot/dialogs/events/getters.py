from typing import TYPE_CHECKING

from aiogram_dialog import DialogManager

from fluentogram import TranslatorRunner
from punq import Container

from domain.entities.event import Event
from domain.entities.stats import Stat
from domain.entities.user import User
from domain.values.base import (
    Integer,
    OID,
)
from domain.values.event import Title
from service.commands.event import GetEventByIDCommand
from service.commands.stats import GetEventStatCommand
from service.mediator.base import Mediator


if TYPE_CHECKING:
    from app.bot.locales.stub import TranslatorRunner  # noqa


async def event_menu_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    return {
        "intro": i18n.event.intro(),
        "add": i18n.button.event.add(),
        "list": i18n.button.event.list(),
        "menu": i18n.button.common.menu(),
    }


async def add_title_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    return {"title": i18n.event.addition.title()}


async def add_deposit_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    return {"deposit": i18n.event.addition.deposit()}


async def addition_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    title: Title = dialog_manager.dialog_data.get("title")
    deposit: Integer = dialog_manager.dialog_data.get("deposit")

    return {
        "event": i18n.event.addition.final(
            title=title.as_generic_type(),
            deposit=deposit.as_generic_type(),
        ),
        "add": i18n.button.common.add(),
        "back": i18n.button.common.back(),
        "menu": i18n.button.common.menu(),
    }


async def list_events_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    user: User = dialog_manager.dialog_data.get("user")
    events: list[Event] = user.events
    result = []

    for index, event in enumerate(events, start=1):
        result.append(
            (event.title.as_generic_type(), event.oid.as_generic_type(), index),
        )

    return {
        "events": result,
        "list": i18n.event.list(),
        "back": i18n.button.common.back(),
        "menu": i18n.button.common.menu(),
    }


async def event_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    container: Container = dialog_manager.middleware_data.get("container")
    mediator: Mediator = container.resolve(Mediator)
    event_id: OID = dialog_manager.dialog_data.get("event_id")

    row_event: list[Event] = await mediator.handle_command(
        command=GetEventByIDCommand(id=event_id),
    )
    row_stat: list[Stat] = await mediator.handle_command(
        command=GetEventStatCommand(event_id=event_id),
    )
    stat: Stat = row_stat[0]
    dialog_manager.dialog_data["event"] = row_event[0]

    return {
        "event": i18n.event.stat(
            title=row_event[0].title.as_generic_type(),
            deposit=row_event[0].deposit.as_generic_type(),
            wins=stat.wins.as_generic_type(),
            loses=stat.loses.as_generic_type(),
            net_profit=stat.net_profit.as_generic_type(),
            roi=stat.roi.as_generic_type(),
            win_rate=stat.win_rate.as_generic_type(),
            avg_ratio=stat.avg_ratio.as_generic_type(),
        ),
        "delete": i18n.button.common.delete(),
        "edit": i18n.button.common.edit(),
        "back": i18n.button.common.back(),
        "menu": i18n.button.common.menu(),
        "add_bet": i18n.button.bet.add(),
        "list_bets": i18n.button.bet.list(),
    }


async def edit_event_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')
    event: Event = dialog_manager.dialog_data.get("event")

    return {
        "intro": i18n.event.edit.intro(
            title=event.title.as_generic_type(),
            deposit=event.deposit.as_generic_type(),
        ),
        "title": i18n.button.event.title(),
        "deposit": i18n.button.event.deposit(),
        "back": i18n.button.common.back(),
        "menu": i18n.button.common.menu(),
    }


async def delete_event_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')
    event: Event = dialog_manager.dialog_data.get("event")

    return {
        "intro": i18n.event.delete.intro(
            title=event.title.as_generic_type(),
            deposit=event.deposit.as_generic_type(),
        ),
        "delete": i18n.button.common.delete(),
        "back": i18n.button.common.back(),
        "menu": i18n.button.common.menu(),
    }
