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
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import Button
from aiogram_dialog.widgets.text import Format

from fluentogram import TranslatorRunner

from app.bot.dialogs import states


if TYPE_CHECKING:
    from app.bot.locales.stub import TranslatorRunner  # noqa


async def no_text(
    message: Message,
    widget: MessageInput,
    dialog_manager: DialogManager,
) -> None:
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')

    await message.answer(
        text=i18n.error.notext(),
    )


async def to_main_menu(
    callback: CallbackQuery,
    button: Button,
    dialog_manager: DialogManager,
    show_mode: ShowMode = ShowMode.AUTO,
):
    await dialog_manager.start(
        state=states.Main.MAIN,
        show_mode=show_mode,
        mode=StartMode.RESET_STACK,
    )


MAIN_MENU_BUTTON = Button(
    Format(
        "{menu}",
    ),
    id="main_menu",
    on_click=to_main_menu,
)
