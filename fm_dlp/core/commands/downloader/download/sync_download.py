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

    def sync_download(self, url: str) -> None:
        options = OptionsBuilder(self.params, self.applied).build()

        YoutubeDL = self._get_ytdlp()
        with YoutubeDL(options) as ydl:
            ydl.download([url])
