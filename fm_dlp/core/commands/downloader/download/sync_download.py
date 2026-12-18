import asyncio
from typing import Any

from ....io import BOLD_YELLOW, echo, info, styled, success
from ..options.builder import OptionsBuilder
from ..params import DownloadParams


class Sync:
    """Single-URL download steps."""

    def __init__(
        self,
        params: DownloadParams,
        applied: dict[str, Any],
    ):
        self.params = params
        self.applied = applied

        self._YoutubeDL = None

    async def download_url(self, url: str) -> str | None:
        """Download a single URL with pre-checks and optional success message."""
        q = self.applied["quiet"]
        if self.applied["codec"] == "wav" and self.applied["metadata"]:
            self.applied["metadata"] = False
            info("WAV format doesn't support metadata embedding", q)

        echo(f"{styled('Starting: ', BOLD_YELLOW)}{url}\n", q)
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
        options = OptionsBuilder(self.params, self.applied).build()

        with self._get_ytdlp()(options) as ydl:  # pyright: ignore[reportArgumentType]
            ydl.download([url])
