from typing import TYPE_CHECKING

from aiogram_dialog import DialogManager

from fluentogram import TranslatorRunner
from punq import Container

from domain.entities.bet import (
    Bet,
    Outcome,
)
from domain.entities.event import Event
from domain.values.base import (
    Integer,
    OID,
)
from domain.values.bet import Ratio
from service.commands.bet import GetBetByIDCommand
from service.mediator.base import Mediator


if TYPE_CHECKING:
    from app.bot.locales.stub import TranslatorRunner  # noqa


async def add_amount_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    return {
        "amount": i18n.bet.addition.amount(),
    }


async def add_ratio_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    return {
        "ratio": i18n.bet.addition.ratio(),
    }


async def add_outcome_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    buttons = [
        i18n.button.bet.win(),
        i18n.button.bet.loss(),
        i18n.button.bet.refund(),
    ]

    return {
        "buttons": buttons,
        "outcome": i18n.bet.addition.outcome(),
    }


async def addition_bet_getter(
    dialog_manager: DialogManager,
    **kwargs,
):
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    event: Event = dialog_manager.dialog_data.get("event")
    amount: Integer = dialog_manager.dialog_data.get("amount")
    ratio: Ratio = dialog_manager.dialog_data.get("ratio")
    outcome: Outcome = dialog_manager.dialog_data.get("outcome")

    return {
        "add": i18n.button.common.add(),
        "back": i18n.button.common.back(),
        "menu": i18n.button.common.menu(),
        "final": i18n.bet.addition.final(
            title=event.title.as_generic_type(),
            amount=amount.as_generic_type(),
            ratio=ratio.as_generic_type(),
            outcome=outcome.value,
        ),
    }


async def list_bets_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    result = []
    event: Event = dialog_manager.dialog_data.get("event")
    bets: list[Bet] = event.bets

    for index, bet in enumerate(bets, start=1):
        result.append(
            (
                f"🎯 {bet.outcome.value.capitalize()} | 💵 {bet.amount.as_generic_type()} | 📈 {bet.ratio.as_generic_type()}", # noqa
                bet.oid.as_generic_type(),
                index,
            ),
        )

    return {
        "bets": result,
        "list": i18n.bet.list(),
        "back": i18n.button.common.back(),
        "menu": i18n.button.common.menu(),
    }


async def bet_getter(
    dialog_manager: DialogManager,
    **kwargs,
):
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    bet_id: OID = dialog_manager.dialog_data.get("bet_id")
    event: Event = dialog_manager.dialog_data.get("event")
    container: Container = dialog_manager.middleware_data.get("container")
    mediator: Mediator = container.resolve(Mediator)

    row_bet: list[Bet] = await mediator.handle_command(
        command=GetBetByIDCommand(
            id=bet_id,
        ),
    )
    bet: Bet = row_bet[0]
    dialog_manager.dialog_data["bet"] = bet

    return {
        "info": i18n.bet.info(
            title=event.title.as_generic_type(),
            amount=bet.amount.as_generic_type(),
            ratio=bet.ratio.as_generic_type(),
            outcome=bet.outcome.value,
        ),
        "edit": i18n.button.common.edit(),
        "delete": i18n.button.common.delete(),
        "back": i18n.button.common.back(),
        "menu": i18n.button.common.menu(),
    }


async def edit_bet_getter(
    dialog_manager: DialogManager,
    **kwargs,
):
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')
    bet: Bet = dialog_manager.dialog_data.get("bet")

    return {
        "intro": i18n.bet.edit.intro(
            amount=bet.amount.as_generic_type(),
            ratio=bet.ratio.as_generic_type(),
            outcome=bet.outcome.value,
        ),
        "back": i18n.button.common.back(),
        "menu": i18n.button.common.menu(),
        "amount": i18n.button.bet.amount(),
        "ratio": i18n.button.bet.ratio(),
        "outcome": i18n.button.bet.outcome(),
    }


async def delete_bet_getter(
    dialog_manager: DialogManager,
    **kwargs,
):
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')
    bet: Bet = dialog_manager.dialog_data.get("bet")

    return {
        "intro": i18n.bet.delete.intro(
            amount=bet.amount.as_generic_type(),
            ratio=bet.ratio.as_generic_type(),
            outcome=bet.outcome.value,
        ),
        "delete": i18n.button.common.delete(),
        "back": i18n.button.common.back(),
        "menu": i18n.button.common.menu(),
    }
