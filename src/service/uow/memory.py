from dataclasses import (
    dataclass,
    field,
)

from service.uow.base import AbstractUnitOfWork


@dataclass
class MemoryUnitOfWork(AbstractUnitOfWork):
    committed: bool = field(
        default=False,
        kw_only=True,
        init=False,
    )

    async def __aenter__(self):
        return await super().__aenter__()

    async def __aexit__(self, *args):
        await super().__aexit__(*args)

    async def commit(self):
        self.committed = True

    async def rollback(self):
        ...
