from typing import Any

from ....io import echo, set_colors
from ..config import DownloadConfig
from ..params import DownloadParams
from ..parser import URLParser
from .sync_download import Sync


class Download:
    """
    Async YouTube audio/video downloader built on top of yt-dlp.

    This class encapsulates the full download lifecycle: URL parsing,
    configuration resolution (including user-defined config), executor
    selection, concurrent task execution, and lazy loading of heavy
    dependencies (yt-dlp).

    Key features:
        - Supports both audio and video formats. For video and container
          formats, a ProcessPoolExecutor is used (transcoding is CPU-bound),
          while audio downloads use a ThreadPoolExecutor (tasks are mostly
          I/O-bound).
        - Concurrency is throttled by the `jobs` parameter via an
          asyncio.Semaphore, preventing system overload.
        - Download results are exposed as an async iterator (`__aiter__`),
          allowing results to be consumed as they complete.
        - Can be used as an async context manager: on exit, the executor
          pool is gracefully shut down.
        - Supports subtitle download/embedding and arbitrary yt-dlp args.

    Args:
        params (DownloadParams): Download parameters
    """

    def __init__(self, params: DownloadParams):
        self.params = params

        self.conf = DownloadConfig(params)
        self.conf.save_config()

        self.c = self.conf.apply_config()
        self.j = self.c["jobs"]

        self._url_list = URLParser(params.url, self.c["quiet"]).parse()

        set_colors(params.color)

        self._executor = self.get_executor()
        self._sync = Sync(self.params, self.c)

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        self._executor.shutdown(wait=True, cancel_futures=False)
        return False

    async def __aiter__(self):
        import asyncio

        s = asyncio.Semaphore(self.j)

        async def run(url: str):
            async with s:
                return await self._sync.download_url(url)

        tasks = [asyncio.create_task(run(u)) for u in self._url_list]
        for task in asyncio.as_completed(tasks):
            yield await task

    def get_executor(self) -> Any:
        from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

        from ....codecs import VIDEO_CONTAINERS

        if self.c["only_video"] or self.c["codec"] in VIDEO_CONTAINERS:
            return ProcessPoolExecutor(self.j)
        else:
            return ThreadPoolExecutor(self.j)

    async def download_all(self) -> None:
        """Download all URLs and echo results as they complete."""
        if not self._url_list:
            return
        async for result in self:
            if result is not None:
                echo(result)


async def run_downloader(params: DownloadParams) -> None:
    """Run downloader with given parameters."""
    async with Download(params) as dl:
        try:
            await dl.download_all()
        except Exception:
            ...
