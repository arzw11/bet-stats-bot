from typing import Literal


class TranslatorRunner:
    def get(self, path: str, **kwargs) -> str: 
        ...
    
    start: Start
    bet: Bet
    event: Event
    stat: Stat
    error: Error
    button: Button


class Start:
    @staticmethod
    def welcome() -> Literal["🎉 Welcome to BetStat!.."]:
        ...


class Bet:
    addition: BetAddition
    edit: BetEdit
    delete: BetDelete

    @staticmethod
    def list() -> Literal["💵 Your Bets List.."]:
        ...

    @staticmethod
    def info(
        *,
        title: str,
        amount: int,
        ratio: float,
        outcome: str,
    ) -> Literal["🎯 Bet Details.."]:
        ...


class BetEdit:
    @staticmethod
    def intro(
        *,
        amount: int,
        ratio: float,
        outcome: str,
    ) -> Literal["✏️ Edit Bet.."]:
        ...


class BetDelete:
    @staticmethod
    def intro(
        *,
        amount: int,
        ratio: float,
        outcome: str,
    ) -> Literal["🗑️ Delete Bet.."]:
        ...

class BetAddition:
    @staticmethod
    def amount() -> Literal["💰 Please enter the bet amount:"]:
        ...

    @staticmethod
    def ratio() -> Literal["📈 Please enter the bet ratio (odds):"]:
        ...

    @staticmethod
    def outcome() -> Literal["🎯 Select the outcome of your bet.."]:
        ...

    @staticmethod
    def final(
        *,
        title: str,
        amount: int,
        ratio: float,
        outcome: str,
    ) -> Literal["🎯 Do you want to add this bet?.."]:
        ...

class Event:
    addition: EventAddition
    edit: EventEdit
    delete: EventDelete

    @staticmethod
    def intro() -> Literal["📅 Events Hub.."]:
        ...

    @staticmethod
    def list() -> Literal["📅 Your Events List.."]:
        ...

    @staticmethod
    def stat(
        *,
        title: str,
        deposit: int,
        wins: int,
        loses: int,
        net_profit: int,
        roi: float,
        win_rate: float,
        avg_ratio: float,
    ) -> Literal["📊 Event Statistics.."]:
        ...


class EventAddition:
    @staticmethod
    def title() -> Literal["🏷️ Please enter the event title:"]:
        ...

    @staticmethod
    def deposit() -> Literal["💰 Enter the deposit amount:"]:
        ...

    @staticmethod
    def final(*, title: str, deposit: int) -> Literal["🎯 Do you want to add this event?.."]:
        ...


class EventEdit:
    @staticmethod
    def intro(*, title: str, deposit: int) -> Literal["✏️ Edit Event"]:
        ...


class EventDelete:
    @staticmethod
    def intro(*, title: str, deposit: int) -> Literal[""]:
        ...


class Stat:
    @staticmethod
    def intro(
        *,
        wins: int,
        loses: int,
        net_profit: int,
        roi: float,
        win_rate: float,
        avg_ratio: float,
    ) -> Literal["📊 Overall Statistics.."]:
        ...

class Error:
    bet: ErrorBet
    event: ErrorEvent

    @staticmethod
    def notext() -> Literal["📝 That doesn’t look like text. Try again."]:
        ...


class ErrorBet:
    @staticmethod
    def amount() -> Literal["❌ Bet amount cannot be negative. Please enter a positive number."]:
        ...

    @staticmethod
    def ratio() -> Literal["❌ Invalid input. Ratio must be a number greater than 1."]:
        ...


class ErrorEvent:
    @staticmethod
    def title() -> Literal["⚠️ Title is too long! Please keep it under 64 characters."]:
        ...

    @staticmethod
    def deposit() -> Literal["❌ Deposit cannot be negative. Please enter a positive amount."]:
        ...


class Button:
    menu: ButtonMenu
    bet: ButtonBet
    event: ButtonEvent
    common: ButtonCommon


class ButtonMenu:
    @staticmethod
    def event() -> Literal["🏆 Events"]:
        ...

    @staticmethod
    def stat() -> Literal["📊 Statistics"]:
        ...


class ButtonBet:
    @staticmethod
    def add() -> Literal["➕ Add New Bet"]:
        ...

    @staticmethod
    def list() -> Literal["📜 List Bets"]:
        ...

    @staticmethod
    def win() -> Literal["✅ Win"]:
        ...

    @staticmethod
    def loss() -> Literal["❌ Loss"]:
        ...

    @staticmethod
    def refund() -> Literal["⚖️ Draw"]:
        ...

    @staticmethod
    def amount() -> Literal["💰 Amount"]:
        ...

    @staticmethod
    def ratio() -> Literal["📈 Ratio"]:
        ...

    @staticmethod
    def outcome() -> Literal["🏆 Outcome"]:
        ...


class ButtonEvent:
    @staticmethod
    def add() -> Literal["➕ Add New Event"]:
        ...

    @staticmethod
    def list() -> Literal["📜 List Events"]:
        ...

    @staticmethod
    def title() -> Literal["📌 Title"]:
        ...

    @staticmethod
    def deposit() -> Literal["💰 Deposit"]:
        ...


class ButtonCommon:
    @staticmethod
    def add() -> Literal["➕ Add"]:
        ...

    @staticmethod
    def back() -> Literal["🔙 Back"]:
        ...

    @staticmethod
    def delete() -> Literal["🔥 Delete"]:
        ...

    @staticmethod
    def edit() -> Literal["✏️ Edit"]:
        ...

    @staticmethod
    def menu() -> Literal["☰ Back to Menu"]:
        ...
