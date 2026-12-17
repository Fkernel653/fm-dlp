import asyncio
from typing import Any

from ....io import BOLD_YELLOW, echo, info, styled, success
from ..options import OptionsBuilder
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
        if self.applied["codec"] == "wav" and self.applied["metadata"]:
            self.applied["metadata"] = False
            if not self.applied["quiet"]:
                echo(info("WAV format doesn't support metadata embedding"))

        if not self.applied["quiet"]:
            echo(f"{styled('Starting:', BOLD_YELLOW)} {url}\n")

        await asyncio.to_thread(self.sync_download, url)

        return f"\n{success(url)}" if not self.applied["quiet"] else None

    def _get_ytdlp(self):
        if self._YoutubeDL is None:
            from yt_dlp import YoutubeDL

            self._YoutubeDL = YoutubeDL
        return self._YoutubeDL

    def extract_urls(self, url: str) -> list[str]:
        """
        Extract individual video URLs from a playlist URL.

        Returns a list of URLs. If the input is a single video (not a playlist),
        returns a list containing the original URL.
        """
        opts = {
            "quiet": True,
            "no_warnings": True,
            "extract_flat": "in_playlist",
            "skip_download": True,
        }
        with self._get_ytdlp()(opts) as ydl:
            info = ydl.extract_info(url, download=False)

        if not info:
            return [url]

        entries = info.get("entries")
        if not entries:
            return [url]

        urls: list[str] = []
        for entry in entries:
            if not entry:
                continue
            if u := entry.get("url"):
                urls.append(u)
            elif entry.get("id"):
                urls.append(f"https://www.youtube.com/watch?v={entry['id']}")

        return urls or [url]

    def sync_download(self, url: str) -> None:
        options = OptionsBuilder(self.params, self.applied).build()

        with self._get_ytdlp()(options) as ydl:
            ydl.download([url])
