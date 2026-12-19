from pathlib import Path
from typing import Any

from ..params import DownloadParams
from .extras import Extras
from .media import Media


class OptionsBuilder:
    """Build yt-dlp options dictionary from DownloadParams."""

    def __init__(self, params: DownloadParams, applied: dict[str, Any]):
        self.params = params
        self.applied = applied

        self._media = Media(self.applied)
        self._extras = Extras(self.applied)

    def build(self) -> dict[str, Any]:
        """Build a complete yt-dlp options dictionary for the download."""
        from ....config.path import PathManager

        pm = PathManager(True, self.params.warnings, self.params.config_file)
        download_path = Path(self.params.path or pm.get_path())

        q, j, r, ffp = (
            self.applied["quiet"],
            self.applied["jobs"],
            self.applied["remote"],
            self.applied["ffmpeg_path"],
        )

        w, o = (
            q or not self.applied["warnings"],
            str(download_path / "%(title)s.%(ext)s"),
        )

        base_opts = {
            "quiet": q,
            "no_warnings": w,
            "outtmpl": o,
            "concurrent_downloads": j,
            "concurrent_fragment_downloads": j,
            "extractor_retries": 3,
            "postprocessors": [],
            "keepvideo": self.applied["keep"],
        }

        if ffp:
            base_opts["ffmpeg_location"] = ffp

        if r:
            rem = "ejs:npm" if r == "npm" else "ejs:github"
            base_opts["remote"] = [rem]

        if not self.params.color:
            base_opts["color"] = "never"

        self._extras.add_cookies(base_opts)
        self._media.build_media_opts(base_opts)

        self._extras.add_subtitles(base_opts)
        self._extras.merge_user_args(base_opts)

        return base_opts
