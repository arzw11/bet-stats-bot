from dataclasses import dataclass

from domain.entities.base import BaseEntity
from domain.values.base import Integer
from domain.values.event import Title


@dataclass
class Event(BaseEntity):
    title: Title
    deposit: Integer

    def __hash__(self) -> int:
        return hash(self.title)

    def __eq__(self, __value: "Event") -> bool:
        return self.title == __value.title
