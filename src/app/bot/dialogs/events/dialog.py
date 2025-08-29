
from aiogram_dialog import (
    Dialog,
    DialogManager,
)

from punq import Container

from app.bot.dialogs.events.windows import (
    addition_window,
    delete_event_window,
    deposit_window,
    edit_event_window,
    event_window,
    list_window,
    main_window,
    title_window,
)
from domain.entities.user import User
from domain.values.user import TelegramID
from service.commands.user import GetUserByTelegramIDCommand
from service.mediator.base import Mediator


async def on_start(
    start_data: dict,
    dialog_manager: DialogManager,
    **kwargs,
):
    container: Container = dialog_manager.middleware_data.get("container")
    mediator: Mediator = container.resolve(Mediator)

    row_user: list[User] = await mediator.handle_command(
        command=GetUserByTelegramIDCommand(
            telegram_id=TelegramID(dialog_manager.event.from_user.id),
        ),
    )
    dialog_manager.dialog_data["user"] = row_user[0]

    if start_data:
        dialog_manager.dialog_data.update(start_data)


event_dialog = Dialog(
    main_window,
    title_window,
    deposit_window,
    addition_window,
    list_window,
    event_window,
    edit_event_window,
    delete_event_window,
    on_start=on_start,
)
