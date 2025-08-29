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
from domain.entities.event import Event
from domain.entities.user import User
from domain.values.base import (
    Integer,
    OID,
)
from domain.values.event import Title
from service.commands.event import (
    AddEventCommand,
    DeleteEventByIDCommand,
    UpdateEventByIDCommand,
)
from service.mediator.base import Mediator


if TYPE_CHECKING:
    from app.bot.locales.stub import TranslatorRunner  # noqa


async def correct_title_handler(
    message: Message,
    widget: ManagedTextInput,
    dialog_manager: DialogManager,
    text: Title,
):
    dialog_manager.dialog_data["title"] = text

    if dialog_manager.dialog_data.get("edit"):
        container: Container = dialog_manager.middleware_data.get("container")
        mediator: Mediator = container.resolve(Mediator)

        event: Event = dialog_manager.dialog_data.get("event")
        event.title = text

        await mediator.handle_command(
            command=UpdateEventByIDCommand(
                id=event.oid,
                event=event,
            ),
        )

        return await dialog_manager.start(
            state=states.Event.EVENT,
            mode=StartMode.RESET_STACK,
            data={
                "event_id": event.oid,
            },
        )

    await dialog_manager.switch_to(
        state=states.Event.DEPOSIT,
        show_mode=ShowMode.SEND,
    )


async def error_title_handler(
    message: Message,
    widget: ManagedTextInput,
    dialog_manager: DialogManager,
    error: Exception,
):
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    await message.answer(text=i18n.error.event.title())


async def correct_deposit_handler(
    message: Message,
    widget: ManagedTextInput,
    dialog_manager: DialogManager,
    text: Integer,
):
    dialog_manager.dialog_data["deposit"] = text

    if dialog_manager.dialog_data.get("edit"):
        container: Container = dialog_manager.middleware_data.get("container")
        mediator: Mediator = container.resolve(Mediator)

        event: Event = dialog_manager.dialog_data.get("event")
        event.deposit = text

        await mediator.handle_command(
            command=UpdateEventByIDCommand(
                id=event.oid,
                event=event,
            ),
        )

        return await dialog_manager.start(
            state=states.Event.EVENT,
            mode=StartMode.RESET_STACK,
            data={
                "event_id": event.oid,
            },
        )

    await dialog_manager.switch_to(
        state=states.Event.ADDITION,
        show_mode=ShowMode.SEND,
    )


async def error_deposit_handler(
    message: Message,
    widget: ManagedTextInput,
    dialog_manager: DialogManager,
    error: Exception,
):
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    await message.answer(text=i18n.error.event.deposit())


async def add_event_handler(
    callback: CallbackQuery,
    button: Button,
    dialog_manager: DialogManager,
):
    container: Container = dialog_manager.middleware_data.get("container")
    mediator: Mediator = container.resolve(Mediator)
    user: User = dialog_manager.dialog_data.get("user")
    event: Event = Event(
        title=dialog_manager.dialog_data.get("title"),
        user_id=user.oid,
        deposit=dialog_manager.dialog_data.get("deposit"),
    )

    await mediator.handle_command(
        command=AddEventCommand(event=event),
    )

    await dialog_manager.start(
        state=states.Event.MAIN,
        mode=StartMode.RESET_STACK,
    )


async def select_event_handler(
    callback: CallbackQuery,
    widget: Select,
    dialog_manager: DialogManager,
    item_id: str,
):
    dialog_manager.dialog_data["event_id"] = OID(item_id)

    await dialog_manager.switch_to(
        state=states.Event.EVENT,
    )


async def edit_event_title_handler(
    callback: CallbackQuery,
    widget: SwitchTo,
    dialog_manager: DialogManager,
):
    dialog_manager.dialog_data["edit"] = True


async def edit_event_deposit_handler(
    callback: CallbackQuery,
    widget: SwitchTo,
    dialog_manager: DialogManager,
):
    dialog_manager.dialog_data["edit"] = True


async def delete_event_handler(
    callback: CallbackQuery,
    widget: SwitchTo,
    dialog_manager: DialogManager,
):
    container: Container = dialog_manager.middleware_data.get("container")
    mediator: Mediator = container.resolve(Mediator)
    event_id: OID = dialog_manager.dialog_data.get("event_id")

    await mediator.handle_command(
        command=DeleteEventByIDCommand(id=event_id),
    )


async def add_bet_handler(
    callback: CallbackQuery,
    button: Button,
    dialog_manager: DialogManager,
):
    event: OID = dialog_manager.dialog_data.get("event")
    await dialog_manager.start(
        state=states.Bet.AMOUNT,
        data={
            "event": event,
        },
        mode=StartMode.RESET_STACK,
    )


async def to_list_bets_handler(
    callback: CallbackQuery,
    button: Button,
    dialog_manager: DialogManager,
):
    event: OID = dialog_manager.dialog_data.get("event")

    await dialog_manager.start(
        state=states.Bet.LIST,
        data={
            "event": event,
        },
        mode=StartMode.RESET_STACK,
    )
