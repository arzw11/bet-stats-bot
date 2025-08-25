from collections import defaultdict
from dataclasses import (
    dataclass,
    field,
)
from typing import Iterable

from service.commands.base import (
    BaseCommand,
    CommandHandler,
    CR,
    CT,
)
from service.exceptions.mediator import CommandHandlersNotRegisteredException
from service.mediator.command import CommandMediator


@dataclass(eq=False)
class Mediator(CommandMediator):
    commands_map: dict[CT, CommandHandler] = field(
        default_factory=lambda: defaultdict(list),
        kw_only=True,
    )

    def register_command(
        self,
        command: CT,
        command_handlers: Iterable[CommandHandler],
    ):
        self.commands_map[command].extend(command_handlers)

    async def handle_command(self, command: BaseCommand) -> Iterable[CR]:
        command_type = command.__class__
        handlers = self.commands_map.get(command_type)

        if not handlers:
            raise CommandHandlersNotRegisteredException(command_type)

        return [await handler.handle(command) for handler in handlers]
