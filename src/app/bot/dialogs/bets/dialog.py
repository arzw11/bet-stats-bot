from aiogram_dialog import (
    Dialog,
    DialogManager,
)

from app.bot.dialogs.bets.windows import (
    addition_window,
    amount_window,
    bet_window,
    delete_bet_window,
    edit_bet_window,
    list_window,
    outcome_window,
    ratio_window,
)


async def on_start(
    start_data: dict,
    dialog_manager: DialogManager,
    **kwargs,
):
    if start_data:
        dialog_manager.dialog_data.update(start_data)


bet_dialog = Dialog(
    amount_window,
    ratio_window,
    outcome_window,
    addition_window,
    list_window,
    bet_window,
    edit_bet_window,
    delete_bet_window,
    on_start=on_start,
)
