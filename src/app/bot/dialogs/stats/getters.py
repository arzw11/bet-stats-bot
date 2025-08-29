from typing import TYPE_CHECKING

from aiogram_dialog import DialogManager

from fluentogram import TranslatorRunner
from punq import Container

from domain.entities.stats import Stat
from domain.entities.user import User
from service.commands.stats import GetAllTimeStatCommand
from service.mediator.base import Mediator


if TYPE_CHECKING:
    from app.bot.locales.stub import TranslatorRunner  # noqa


async def stat_getter(
    dialog_manager: DialogManager,
    **kwargs,
):
    i18n: TranslatorRunner = dialog_manager.middleware_data.get('i18n')
    container: Container = dialog_manager.middleware_data.get("container")
    mediator: Mediator = container.resolve(Mediator)
    user: User = dialog_manager.dialog_data.get("user")

    row_stat: list[Stat] = await mediator.handle_command(
        command=GetAllTimeStatCommand(
            user_id=user.oid,
        ),
    )
    stat: Stat = row_stat[0]

    return {
        "intro": i18n.stat.intro(
            wins=stat.wins.as_generic_type(),
            loses=stat.loses.as_generic_type(),
            net_profit=stat.net_profit.as_generic_type(),
            roi=stat.roi.as_generic_type(),
            win_rate=stat.win_rate.as_generic_type(),
            avg_ratio=stat.avg_ratio.as_generic_type(),
        ),
        "menu": i18n.button.common.menu(),
    }
