from venv import logger

from aiogram import Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import CommandStart
from aiogram.types import (
    ErrorEvent,
    Message,
    ReplyKeyboardRemove,
)
from aiogram_dialog import (
    DialogManager,
    ShowMode,
    StartMode,
)

from punq import Container

from app.bot.dialogs import states
from app.bot.filters.chat_filters import ChatTypeFilter
from app.bot.utils.i18n import get_i18n
from domain.entities.user import User
from domain.exceptions.user import UserNotFoundException
from domain.values.user import (
    TelegramID,
    Username,
)
from service.commands.user import (
    AddUserCommand,
    GetUserByTelegramIDCommand,
)
from service.init import init_container
from service.mediator.base import Mediator


router = Router()
router.message.filter(ChatTypeFilter(["private"]))


@router.message(CommandStart())
async def start_handler(message: Message, dialog_manager: DialogManager):
    container: Container = dialog_manager.middleware_data.get("container")
    mediator: Mediator = container.resolve(Mediator)

    try:
        raw_user: list[User] = await mediator.handle_command(
            command=GetUserByTelegramIDCommand(
                telegram_id=TelegramID(message.from_user.id),
            ),
        )
        user: User = raw_user[0]

    except UserNotFoundException:
        user: User = User(
            username=Username(message.from_user.full_name),
            telegram_id=TelegramID(message.from_user.id),
        )
        await mediator.handle_command(
            command=AddUserCommand(
                user=user,
            ),
        )

    finally:
        await dialog_manager.start(
            state=states.Main.MAIN,
            mode=StartMode.RESET_STACK,
            data={"user": user},
        )


async def on_unknown_intent(event: ErrorEvent, dialog_manager: DialogManager):
    logger.info("on_unknown_intent triggered for update: %s", event.update)
    container: Container = init_container()
    dialog_manager.middleware_data["container"] = container
    mediator: Mediator = container.resolve(Mediator)

    # Example of handling UnknownIntent Error and starting new dialog.
    if event.update.callback_query:
        locale = event.update.callback_query.from_user.language_code
        dialog_manager.middleware_data["i18n"] = get_i18n(locale=locale)

        user_id = event.update.callback_query.from_user.id
        raw_user: list[User] = await mediator.handle_command(
            command=GetUserByTelegramIDCommand(
                telegram_id=TelegramID(user_id),
            ),
        )
        user: User = raw_user[0]
        logger.info("Handling callback_query from user_id=%s", user_id)
        await event.update.callback_query.answer(
            "Bot process was restarted due to maintenance.\n"
            "Redirecting to main menu.",
        )
        if event.update.callback_query.message:
            try:
                await event.update.callback_query.message.delete()
                logger.info("Deleted callback query message for user_id=%s", user_id)
            except TelegramBadRequest:
                logger.warning("Failed to delete callback query message for user_id=%s", user_id) # noqa

        await dialog_manager.start(
            state=states.Main.MAIN,
            data={"user": user},
            mode=StartMode.RESET_STACK,
            show_mode=ShowMode.SEND,
        )
    elif event.update.message:
        locale = event.update.message.from_user.language_code
        dialog_manager.middleware_data["i18n"] = get_i18n(locale=locale)
        user_id = event.update.message.from_user.id
        raw_user: list[User] = await mediator.handle_command(
            command=GetUserByTelegramIDCommand(
                telegram_id=TelegramID(user_id),
            ),
        )
        user: User = raw_user[0]
        logger.info("Handling message from user_id=%s", user_id)
        await event.update.message.answer(
            "Bot process was restarted due to maintenance.\n"
            "Redirecting to main menu.",
            reply_markup=ReplyKeyboardRemove(),
        )
        await dialog_manager.start(
            state=states.Main.MAIN,
            data={"user": user},
            mode=StartMode.RESET_STACK,
            show_mode=ShowMode.SEND,
        )
    else:
        logger.warning("Unknown intent received with no message or callback_query in update: %s", event.update)
