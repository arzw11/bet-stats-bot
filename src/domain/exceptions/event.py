from dataclasses import dataclass

from domain.exceptions.base import ApplicationException


@dataclass(eq=False)
class TitleTooLongException(ApplicationException):
    text: str

    @property
    def message(self) -> str:
        return f"The title is too long: '{self.text[:64]}'"


@dataclass(eq=False)
class EventExistException(ApplicationException):
    text: str

    @property
    def message(self) -> str:
        return f"Event {self.text} already exists."


@dataclass(eq=False)
class EventNotFoundException(ApplicationException):
    text: str

    @property
    def message(self) -> str:
        return f"Event {self.text} not found."
