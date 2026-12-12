import asyncio
from collections.abc import AsyncIterator, Awaitable, Callable


class Iterator:
    """Async iteration over download tasks."""

    def __init__(
        self,
        url_list: list[str],
        jobs: int,
        download_one: Callable[[str], Awaitable[str | None]],
    ):
        self.url_list = url_list
        self.jobs = jobs
        self.download_one = download_one

    async def aiter(self) -> AsyncIterator[str | None]:
        s = asyncio.Semaphore(self.jobs)

        async def run(url: str):
            async with s:
                return await self.download_one(url)

        tasks = [asyncio.create_task(run(u)) for u in self.url_list]
        for task in asyncio.as_completed(tasks):
            yield await task
