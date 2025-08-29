from aiogram_dialog import Window
from aiogram_dialog.widgets.text import Format

from app.bot.dialogs import states
from app.bot.dialogs.common import MAIN_MENU_BUTTON
from app.bot.dialogs.stats.getters import stat_getter


main_window = Window(
    Format(
        text="{intro}",
    ),
    MAIN_MENU_BUTTON,
    state=states.Stat.MAIN,
    getter=stat_getter,
)
