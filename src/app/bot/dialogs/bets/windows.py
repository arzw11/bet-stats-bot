from aiogram.enums import ContentType
from aiogram_dialog import Window
from aiogram_dialog.widgets.common import sync_scroll
from aiogram_dialog.widgets.input import (
    MessageInput,
    TextInput,
)
from aiogram_dialog.widgets.kbd import (
    Back,
    Button,
    Row,
    ScrollingGroup,
    Select,
    SwitchTo,
)
from aiogram_dialog.widgets.text import (
    Format,
    List,
    Multi,
)

from app.bot.dialogs import states
from app.bot.dialogs.bets.getters import (
    add_amount_getter,
    add_outcome_getter,
    add_ratio_getter,
    addition_bet_getter,
    bet_getter,
    delete_bet_getter,
    edit_bet_getter,
    list_bets_getter,
)
from app.bot.dialogs.bets.handlers import (
    add_new_bet_handler,
    back_from_bet_to_event_handler,
    back_to_event_handler,
    correct_amount_handler,
    correct_ratio_handler,
    delete_bet_handler,
    edit_bet_amount_handler,
    edit_bet_outcome_handler,
    edit_bet_ratio_handler,
    error_amount_handler,
    error_ratio_handler,
    outcome_handler,
    select_bet_handler,
)
from app.bot.dialogs.bets.validators import (
    validate_amount,
    validate_ratio,
)
from app.bot.dialogs.common import (
    MAIN_MENU_BUTTON,
    no_text,
)


amount_window = Window(
    Format(
        text="{amount}",
    ),
    TextInput(
        id="amount",
        type_factory=validate_amount,
        on_success=correct_amount_handler,
        on_error=error_amount_handler,
    ),
    MessageInput(
        func=no_text,
        content_types=ContentType.ANY,
    ),
    state=states.Bet.AMOUNT,
    getter=add_amount_getter,
)


ratio_window = Window(
    Format(
        text="{ratio}",
    ),
    TextInput(
        id="ratio",
        type_factory=validate_ratio,
        on_success=correct_ratio_handler,
        on_error=error_ratio_handler,
    ),
    MessageInput(
        func=no_text,
        content_types=ContentType.ANY,
    ),
    state=states.Bet.RATIO,
    getter=add_ratio_getter,
)


outcome_window = Window(
    Format(
        text="{outcome}",
    ),
    Select(
        Format(
            text="{item}",
        ),
        id="outcome",
        item_id_getter=lambda x: x,
        items="buttons",
        on_click=outcome_handler,
    ),
    state=states.Bet.OUTCOME,
    getter=add_outcome_getter,
)


addition_window = Window(
    Format(
        text="{final}",
    ),
    Button(
        Format(
            text="{add}",
        ),
        id="add_bet_button",
        on_click=add_new_bet_handler,
    ),
    Row(
        Button(
            Format(
                text="{back}",
            ),
            id="back_to_event",
            on_click=back_to_event_handler,
        ),
        MAIN_MENU_BUTTON,
    ),
    state=states.Bet.ADDITION,
    getter=addition_bet_getter,
)


list_window = Window(
    Multi(
        Format(
            text="{list}",
        ),
        List(
            Format(
                text="{pos}. {item[0]}",
            ),
            items="bets",
            id="list_bets_scroll",
            page_size=5,
        ),
        sep="\n\n",
    ),
    ScrollingGroup(
        Select(
            Format(
                text="{item[0]}",
            ),
            id="select_bet",
            item_id_getter=lambda x: x[1],
            items="bets",
            on_click=select_bet_handler,
        ),
        id="bet_list",
        width=1,
        height=5,
        on_page_changed=sync_scroll("list_bets_scroll"),
    ),
    Row(
        Button(
            Format(
                text="{back}",
            ),
            id="back_to_event_list",
            on_click=back_from_bet_to_event_handler,
        ),
        MAIN_MENU_BUTTON,
    ),
    state=states.Bet.LIST,
    getter=list_bets_getter,
)


bet_window = Window(
    Format(
        text="{info}",
    ),
    Row(
        SwitchTo(
            Format(
                text="{edit}",
            ),
            id="edit_bet",
            state=states.Bet.EDIT,
        ),
        SwitchTo(
            Format(
                text="{delete}",
            ),
            id="delete_bet",
            state=states.Bet.DELETE,
        ),
    ),
    Row(
        Back(
            Format(
                text="{back}",
            ),
            id="back_to_list_bets",
        ),
        MAIN_MENU_BUTTON,
    ),
    state=states.Bet.BET,
    getter=bet_getter,
)


edit_bet_window = Window(
    Format(
        text="{intro}",
    ),
    Row(
        SwitchTo(
            Format(
                text="{amount}",
            ),
            id="edit_amount",
            state=states.Bet.AMOUNT,
            on_click=edit_bet_amount_handler,
        ),
        SwitchTo(
            Format(
                text="{ratio}",
            ),
            id="edit_ratio",
            state=states.Bet.RATIO,
            on_click=edit_bet_ratio_handler,
        ),
        SwitchTo(
            Format(
                text="{outcome}",
            ),
            id="edit_outcome",
            state=states.Bet.OUTCOME,
            on_click=edit_bet_outcome_handler,
        ),
    ),
    Row(
        SwitchTo(
            Format(
                text="{back}",
            ),
            id="back_from_edit_bet",
            state=states.Bet.BET,
        ),
        MAIN_MENU_BUTTON,
    ),
    state=states.Bet.EDIT,
    getter=edit_bet_getter,
)


delete_bet_window = Window(
    Format(
        text="{intro}",
    ),
    Button(
        Format(
            text="{delete}",
        ),
        id="confirm_to_delete_bet",
        on_click=delete_bet_handler,
    ),
    Row(
        SwitchTo(
            Format(
                text="{back}",
            ),
            id="back_from_delete_bet",
            state=states.Bet.BET,
        ),
        MAIN_MENU_BUTTON,
    ),
    state=states.Bet.DELETE,
    getter=delete_bet_getter,
)
