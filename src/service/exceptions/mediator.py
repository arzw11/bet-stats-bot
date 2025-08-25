from dataclasses import dataclass

from service.exceptions.base import ServiceException


@dataclass(eq=False)
class CommandHandlersNotRegisteredException(ServiceException):
    command_type: type

    @property
    def message(self) -> str:
        return f"No handler registered for command type '{self.command_type.__name__}'."
