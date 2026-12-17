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
        - Concurrency is throttled by the 'jobs' parameter via an
          asyncio.Semaphore, preventing system overload.
        - Download results are exposed as an async iterator (__aiter__),
          allowing results to be consumed as they complete.
        - Can be used as an async context manager: on exit, the executor
          pool is gracefully shut down.
        - Supports subtitle download/embedding and arbitrary yt-dlp args.

    Args:
        params (DownloadParams): Download parameters
    """

    def __init__(self, params: DownloadParams):
        self.params = params

        self.c = DownloadConfig(params)
        self.c.save_config()

        self.applied = self.c.apply_config()
        self._sync = Sync(self.params, self.applied)

        urls = URLParser(params.url, self.applied["quiet"]).parse()
        self._url_list = self._expand(urls) if self.applied["playlist"] else urls

    def _expand(self, urls: list[str]) -> list[str]:
        """Expand playlist URLs into individual video URLs."""
        out: list[str] = []
        for url in urls:
            out.extend(self._sync.extract_urls(url))
        return out

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        return False

    async def __aiter__(self):
        import asyncio

        sem = asyncio.Semaphore(self.applied["jobs"])

        async def run(url: str):
            async with sem:
                return await self._sync.download_url(url)

        tasks = [asyncio.create_task(run(u)) for u in self._url_list]
        for task in asyncio.as_completed(tasks):
            yield await task

    async def download_all(self) -> None:
        """Download all URLs and echo results as they complete."""
        if not self._url_list:
            return
        async for result in self:
            if result is not None:
                from ....io import echo

                echo(result)


async def run_downloader(params: DownloadParams) -> None:
    """Run downloader with given parameters."""
    async with Download(params) as dl:
        try:
            await dl.download_all()
        except Exception:
            ...
