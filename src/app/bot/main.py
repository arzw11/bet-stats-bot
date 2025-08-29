import asyncio

from aiogram import (
    Bot,
    Dispatcher,
)
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import ExceptionTypeFilter
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram_dialog import setup_dialogs
from aiogram_dialog.api.exceptions import UnknownIntent

from fluentogram import TranslatorHub
from punq import Container

from app.bot.dialogs.bets.dialog import bet_dialog
from app.bot.dialogs.events.dialog import event_dialog
from app.bot.dialogs.main import main_dialog
from app.bot.dialogs.stats.dialog import stat_dialog
from app.bot.handlers.private_handlers import (
    on_unknown_intent,
    router as private_handlers,
)
from app.bot.middlewares.container import ContainerMiddleware
from app.bot.middlewares.i18n import TranslatorRunnerMiddleware
from app.bot.utils.i18n import create_translator_hub
from service.init import init_container
from settings.config import Settings


async def main():
    container: Container = init_container()
    settings: Settings = container.resolve(Settings)

    bot = Bot(
        token=settings.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    storage = MemoryStorage()

    dp = Dispatcher(storage=storage)

    translator_hub: TranslatorHub = create_translator_hub()

    dp.include_routers(private_handlers)
    dp.errors.register(
        on_unknown_intent,
        ExceptionTypeFilter(UnknownIntent),
    )
    dp.update.middleware(ContainerMiddleware())
    dp.update.middleware(TranslatorRunnerMiddleware())

    dp.include_routers(
        main_dialog,
        bet_dialog,
        event_dialog,
        stat_dialog,
    )

    setup_dialogs(dp)
    await dp.start_polling(bot, _translator_hub=translator_hub)

if __name__ == "__main__":
    asyncio.run(main())
