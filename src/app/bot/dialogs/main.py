from typing import TYPE_CHECKING

from aiogram_dialog import (
    Dialog,
    DialogManager,
    LaunchMode,
    StartMode,
    Window,
)
from aiogram_dialog.widgets.kbd import Start
from aiogram_dialog.widgets.text import Format

from fluentogram import TranslatorRunner
from punq import Container

from app.bot.dialogs import states
from domain.entities.user import User
from domain.values.user import TelegramID
from service.commands.user import GetUserByTelegramIDCommand
from service.mediator.base import Mediator


if TYPE_CHECKING:
    from app.bot.locales.stub import TranslatorRunner  # noqa


async def on_start(
    start_data: dict,
    dialog_manager: DialogManager,
    **kwargs,
):
    if start_data:
        user: User = start_data.get("user")

        dialog_manager.dialog_data["user"] = user

    else:
        container: Container = dialog_manager.middleware_data.get("container")
        mediator: Mediator = container.resolve(Mediator)

        telgram_id = TelegramID(dialog_manager.event.from_user.id)
        row_user: list[User] = await mediator.handle_command(
            command=GetUserByTelegramIDCommand(
                telegram_id=telgram_id,
            ),
        )
        dialog_manager.dialog_data["user"] = row_user[0]


async def menu_getter(
    dialog_manager: DialogManager,
    **kwargs,
) -> dict:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    return {
        "welcome": i18n.start.welcome(),
        "event": i18n.button.menu.event(),
        "stats": i18n.button.menu.stat(),
    }


main_dialog = Dialog(
    Window(
        Format(
            text="{welcome}",
        ),
        Start(
            Format(
                text="{event}",
            ),
            id="events",
            state=states.Event.MAIN,
            mode=StartMode.RESET_STACK,
        ),
        Start(
            Format(
                text="{stats}",
            ),
            id="stats",
            state=states.Stat.MAIN,
            mode=StartMode.RESET_STACK,
        ),
        state=states.Main.MAIN,
        getter=menu_getter,
    ),
    launch_mode=LaunchMode.ROOT,
    on_start=on_start,
)
