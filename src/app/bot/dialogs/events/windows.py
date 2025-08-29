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
    Start,
    SwitchTo,
)
from aiogram_dialog.widgets.text import (
    Format,
    List,
    Multi,
)

from app.bot.dialogs import states
from app.bot.dialogs.common import (
    MAIN_MENU_BUTTON,
    no_text,
)
from app.bot.dialogs.events.getters import (
    add_deposit_getter,
    add_title_getter,
    addition_getter,
    delete_event_getter,
    edit_event_getter,
    event_getter,
    event_menu_getter,
    list_events_getter,
)
from app.bot.dialogs.events.handlers import (
    add_bet_handler,
    add_event_handler,
    correct_deposit_handler,
    correct_title_handler,
    delete_event_handler,
    edit_event_deposit_handler,
    edit_event_title_handler,
    error_deposit_handler,
    error_title_handler,
    select_event_handler,
    to_list_bets_handler,
)
from app.bot.dialogs.events.validators import (
    validate_deposit,
    validate_title,
)


main_window = Window(
    Format(
        text="{intro}",
    ),
    Row(
        Start(
            Format(
                text="{add}",
            ),
            id="title",
            state=states.Event.TITLE,
        ),
        Start(
            Format(
                text="{list}",
            ),
            id="list_of_events",
            state=states.Event.LIST,
        ),
    ),
    MAIN_MENU_BUTTON,
    state=states.Event.MAIN,
    getter=event_menu_getter,
)

title_window = Window(
    Format(
        text="{title}",
    ),
    TextInput(
        id="title",
        type_factory=validate_title,
        on_success=correct_title_handler,
        on_error=error_title_handler,
    ),
    MessageInput(
        func=no_text,
        content_types=ContentType.ANY,
    ),
    state=states.Event.TITLE,
    getter=add_title_getter,
)


deposit_window = Window(
    Format(
        text="{deposit}",
    ),
    TextInput(
        id="title",
        type_factory=validate_deposit,
        on_success=correct_deposit_handler,
        on_error=error_deposit_handler,
    ),
    MessageInput(
        func=no_text,
        content_types=ContentType.ANY,
    ),
    state=states.Event.DEPOSIT,
    getter=add_deposit_getter,
)


addition_window = Window(
    Format(
        text="{event}",
    ),
    Button(
        Format(
            text="{add}",
        ),
        id="add_event",
        on_click=add_event_handler,
    ),
    Row(
        Start(
            Format(
                text="{back}",
            ),
            id="back_to_event",
            state=states.Event.MAIN,
        ),
        MAIN_MENU_BUTTON,
    ),
    state=states.Event.ADDITION,
    getter=addition_getter,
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
            items="events",
            id="list_scroll",
            page_size=5,
        ),
        sep="\n\n",
    ),
    ScrollingGroup(
        Select(
            Format(
                text="{item[0]}",
            ),
            id="select_event",
            item_id_getter=lambda x: x[1],
            items="events",
            on_click=select_event_handler,
        ),
        id="event_list",
        width=1,
        height=5,
        on_page_changed=sync_scroll("list_scroll"),
    ),
    Row(
        Start(
            Format(
                text="{back}",
            ),
            id="back_to_event",
            state=states.Event.MAIN,
        ),
        MAIN_MENU_BUTTON,
    ),
    state=states.Event.LIST,
    getter=list_events_getter,
)


event_window = Window(
    Format(
        text="{event}",
    ),
    Row(
        SwitchTo(
            Format(
                text="{edit}",
            ),
            id="edit_event",
            state=states.Event.EDIT,
        ),
        SwitchTo(
            Format(
                text="{delete}",
            ),
            id="delete_event",
            state=states.Event.DELETE,
        ),
    ),
    Row(
        Button(
            Format(
                text="{add_bet}",
            ),
            id="add_bet",
            on_click=add_bet_handler,
        ),
        Button(
            Format(
                text="{list_bets}",
            ),
            id="to_list_bet",
            on_click=to_list_bets_handler,
        ),
    ),
    Row(
        Back(
            Format(
                text="{back}",
            ),
            id="back_to_list",
        ),
        MAIN_MENU_BUTTON,
    ),
    state=states.Event.EVENT,
    getter=event_getter,
)

edit_event_window = Window(
    Format(
        text="{intro}",
    ),
    Row(
        SwitchTo(
            Format(
                text="{title}",
            ),
            id="edit_title",
            state=states.Event.TITLE,
            on_click=edit_event_title_handler,
        ),
        SwitchTo(
            Format(
                text="{deposit}",
            ),
            id="edit_deposit",
            state=states.Event.DEPOSIT,
            on_click=edit_event_deposit_handler,
        ),
    ),
    Row(
        SwitchTo(
            Format(
                text="{back}",
            ),
            id="back_from_edit_event",
            state=states.Event.EVENT,
        ),
        MAIN_MENU_BUTTON,
    ),
    state=states.Event.EDIT,
    getter=edit_event_getter,
)

delete_event_window = Window(
    Format(
        text="{intro}",
    ),
    Start(
        Format(
            text="{delete}",
        ),
        id="confirm_to_delete_event",
        on_click=delete_event_handler,
        state=states.Event.LIST,
    ),
    Row(
        SwitchTo(
            Format(
                text="{back}",
            ),
            id="back_from_delete_event",
            state=states.Event.EVENT,
        ),
        MAIN_MENU_BUTTON,
    ),
    state=states.Event.DELETE,
    getter=delete_event_getter,
)
