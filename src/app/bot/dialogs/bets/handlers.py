from typing import TYPE_CHECKING

from aiogram.types import (
    CallbackQuery,
    Message,
)
from aiogram_dialog import (
    DialogManager,
    ShowMode,
    StartMode,
)
from aiogram_dialog.widgets.input import ManagedTextInput
from aiogram_dialog.widgets.kbd import (
    Button,
    Select,
    SwitchTo,
)

from fluentogram import TranslatorRunner
from punq import Container

from app.bot.dialogs import states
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
from service.commands.bet import (
    AddBetCommand,
    DeleteBetByIDCommand,
    UpdateBetByIDCommand,
)
from service.commands.event import GetEventByIDCommand
from service.mediator.base import Mediator


if TYPE_CHECKING:
    from app.bot.locales.stub import TranslatorRunner  # noqa


async def correct_amount_handler(
    message: Message,
    widget: ManagedTextInput,
    dialog_manager: DialogManager,
    text: Integer,
):
    dialog_manager.dialog_data["amount"] = text

    if dialog_manager.dialog_data.get("edit"):
        container: Container = dialog_manager.middleware_data.get("container")
        mediator: Mediator = container.resolve(Mediator)

        bet: Bet = dialog_manager.dialog_data.get("bet")
        event: Event = dialog_manager.dialog_data.get("event")
        bet.amount = text

        await mediator.handle_command(
            command=UpdateBetByIDCommand(
                id=bet.oid,
                bet=bet,
            ),
        )
        row_event: list[Event] = await mediator.handle_command(
            command=GetEventByIDCommand(
                id=event.oid,
            ),
        )
        return await dialog_manager.start(
            state=states.Bet.BET,
            data={
                "event": row_event[0],
                "bet_id": bet.oid,
            },
            mode=StartMode.RESET_STACK,
        )

    await dialog_manager.switch_to(
        state=states.Bet.RATIO,
        show_mode=ShowMode.SEND,
    )


async def error_amount_handler(
    message: Message,
    widget: ManagedTextInput,
    dialog_manager: DialogManager,
    error: Exception,
):
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    await message.answer(text=i18n.error.bet.amount())


async def correct_ratio_handler(
    message: Message,
    widget: ManagedTextInput,
    dialog_manager: DialogManager,
    text: Ratio,
):
    dialog_manager.dialog_data["ratio"] = text

    if dialog_manager.dialog_data.get("edit"):
        container: Container = dialog_manager.middleware_data.get("container")
        mediator: Mediator = container.resolve(Mediator)

        bet: Bet = dialog_manager.dialog_data.get("bet")
        event: Event = dialog_manager.dialog_data.get("event")
        bet.ratio = text

        await mediator.handle_command(
            command=UpdateBetByIDCommand(
                id=bet.oid,
                bet=bet,
            ),
        )
        row_event: list[Event] = await mediator.handle_command(
            command=GetEventByIDCommand(
                id=event.oid,
            ),
        )
        return await dialog_manager.start(
            state=states.Bet.BET,
            data={
                "event": row_event[0],
                "bet_id": bet.oid,
            },
            mode=StartMode.RESET_STACK,
        )

    await dialog_manager.switch_to(
        state=states.Bet.OUTCOME,
        show_mode=ShowMode.SEND,
    )


async def error_ratio_handler(
    message: Message,
    widget: ManagedTextInput,
    dialog_manager: DialogManager,
    error: Exception,
):
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    await message.answer(text=i18n.error.bet.ratio())


async def outcome_handler(
    callback: CallbackQuery,
    button: Select,
    dialog_manager: DialogManager,
    item_id: str,
):
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    buttons = {
        i18n.button.bet.win(): Outcome.WIN,
        i18n.button.bet.loss(): Outcome.LOSS,
        i18n.button.bet.refund(): Outcome.REFUND,
    }
    if dialog_manager.dialog_data.get("edit"):
        container: Container = dialog_manager.middleware_data.get("container")
        mediator: Mediator = container.resolve(Mediator)

        bet: Bet = dialog_manager.dialog_data.get("bet")
        event: Event = dialog_manager.dialog_data.get("event")
        bet.outcome = buttons[item_id]

        await mediator.handle_command(
            command=UpdateBetByIDCommand(
                id=bet.oid,
                bet=bet,
            ),
        )
        row_event: list[Event] = await mediator.handle_command(
            command=GetEventByIDCommand(
                id=event.oid,
            ),
        )
        return await dialog_manager.start(
            state=states.Bet.BET,
            data={
                "event": row_event[0],
                "bet_id": bet.oid,
            },
            mode=StartMode.RESET_STACK,
        )

    dialog_manager.dialog_data["outcome"] = buttons[item_id]

    await dialog_manager.switch_to(
        state=states.Bet.ADDITION,
        show_mode=ShowMode.AUTO,
    )


async def add_new_bet_handler(
    callback: CallbackQuery,
    button: Button,
    dialog_manager: DialogManager,
):
    container: Container = dialog_manager.middleware_data.get("container")
    mediator: Mediator = container.resolve(Mediator)

    event: Event = dialog_manager.dialog_data.get("event")
    event_id: OID = event.oid
    bet: Bet = Bet(
        event_id=event_id,
        amount=dialog_manager.dialog_data.get("amount"),
        ratio=dialog_manager.dialog_data.get("ratio"),
        outcome=dialog_manager.dialog_data.get("outcome"),
    )
    await mediator.handle_command(
        command=AddBetCommand(
            bet=bet,
        ),
    )

    await dialog_manager.start(
        state=states.Event.EVENT,
        data={
            "event_id": event_id,
        },
        mode=StartMode.RESET_STACK,
    )


async def back_to_event_handler(
    callback: CallbackQuery,
    button: Button,
    dialog_manager: DialogManager,
):
    event: Event = dialog_manager.dialog_data.get("event")
    event_id: OID = event.oid

    await dialog_manager.start(
        state=states.Event.EVENT,
        data={
            "event_id": event_id,
        },
        mode=StartMode.RESET_STACK,
    )


async def select_bet_handler(
    callback: CallbackQuery,
    widget: Select,
    dialog_manager: DialogManager,
    item_id: str,
):
    dialog_manager.dialog_data["bet_id"] = OID(item_id)

    await dialog_manager.switch_to(
        state=states.Bet.BET,
    )


async def edit_bet_amount_handler(
    callback: CallbackQuery,
    widget: SwitchTo,
    dialog_manager: DialogManager,
):
    dialog_manager.dialog_data["edit"] = True


async def edit_bet_ratio_handler(
    callback: CallbackQuery,
    widget: SwitchTo,
    dialog_manager: DialogManager,
):
    dialog_manager.dialog_data["edit"] = True


async def edit_bet_outcome_handler(
    callback: CallbackQuery,
    widget: SwitchTo,
    dialog_manager: DialogManager,
):
    dialog_manager.dialog_data["edit"] = True


async def delete_bet_handler(
    callback: CallbackQuery,
    widget: Button,
    dialog_manager: DialogManager,
):
    container: Container = dialog_manager.middleware_data.get("container")
    mediator: Mediator = container.resolve(Mediator)
    bet: Bet = dialog_manager.dialog_data.get("bet")
    event: Event = dialog_manager.dialog_data.get("event")

    await mediator.handle_command(
        command=DeleteBetByIDCommand(
            id=bet.oid,
        ),
    )
    row_event: list[Event] = await mediator.handle_command(
        command=GetEventByIDCommand(
            id=event.oid,
        ),
    )

    await dialog_manager.start(
        state=states.Bet.LIST,
        data={
            "event": row_event[0],
        },
        mode=StartMode.RESET_STACK,
    )


async def back_from_bet_to_event_handler(
    callback: CallbackQuery,
    widget: Button,
    dialog_manager: DialogManager,
):
    event: Event = dialog_manager.dialog_data.get("event")

    await dialog_manager.start(
        state=states.Event.EVENT,
        data={
            "event_id": event.oid,
        },
        mode=StartMode.RESET_STACK,
    )
