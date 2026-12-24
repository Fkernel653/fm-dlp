import asyncio
from typing import Any

from ....io import BOLD_WHITE, echo, info, styled, success
from ..options.builder import OptionsBuilder
from ..params import DownloadParams


class SyncDownload:
    """
    Synchronous single-URL download layer built on top of yt-dlp.

    Blocking parts of the download lifecycle: option building, playlist
    expansion, and the synchronous download call. Driven from async code
    via ``asyncio.to_thread`` by :class:`AsyncDownload`.

    Key features:
        - Lazy yt-dlp loading (``_get_ytdlp``).
        - Playlist expansion via ``extract_urls`` (flat, fallback to URL).
        - Applies ``applied`` config, normalizes incompatible combos
          (e.g. disables metadata for WAV).
        - ``download_url`` returns a formatted success message for streaming.
    """

    def __init__(
        self,
        params: DownloadParams,
        applied: dict[str, Any],
    ):
        self.params = params
        self.applied = applied

        self.opts = OptionsBuilder(self.params, self.applied).build()
        self._YoutubeDL = None

    async def download_url(self, url: str) -> str | None:
        """Download a single URL with pre-checks and optional success message."""
        BOLD_BLUE = "\033[1;34m"
        q = self.applied["quiet"]
        if self.applied["codec"] == "wav" and self.applied["metadata"]:
            self.applied["metadata"] = False
            info("WAV format doesn't support metadata embedding", q)

        echo(f"{BOLD_BLUE}Starting: {styled(url, BOLD_WHITE)}\n", q)
        await asyncio.to_thread(self.sync_download, url)

        return f"\n{success(url, q, False)}"

    def _get_ytdlp(self):
        if self._YoutubeDL is None:
            from yt_dlp import YoutubeDL

            self._YoutubeDL = YoutubeDL
        return self._YoutubeDL

    def extract_urls(self, url: str) -> list[str]:
        """Extract individual video URLs from a playlist URL."""
        opts = {
            "quiet": True,
            "no_warnings": True,
            "extract_flat": "in_playlist",
            "skip_download": True,
        }
        with self._get_ytdlp()(opts) as ydl:  # pyright: ignore[reportArgumentType]
            info = ydl.extract_info(url, download=False)

        if not info:
            return [url]

        entries = info.get("entries")
        if not entries:
            return [url]

        urls: list[str] = []
        for e in entries:
            if not e:
                continue
            if u := e.get("url"):
                urls.append(u)
            elif id := e.get("id"):
                urls.append(f"https://youtu.be/{id}")

        return urls or [url]

    def sync_download(self, url: str) -> None:
        """Download the URL synchronously using configured yt-dlp options."""
        with self._get_ytdlp()(self.opts) as ydl:  # pyright: ignore[reportArgumentType]
            ydl.download([url])
