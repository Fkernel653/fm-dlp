from pathlib import Path
from typing import Any

from ..params import DownloadParams
from .codecs import AUDIO_CODECS, VIDEO_CONTAINERS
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
        from ...config.path import PathManager

        pm = PathManager(True, False, self.params.config_file)
        path = Path(self.params.path or pm.get_path())

        q, w, j = (
            self.applied["quiet"],
            self.applied["warnings"],
            self.applied["jobs"],
        )

        if not path.is_dir():
            from ....io import warning

            warning("Failed to find download path. Home directory is used!", w)
            path = Path.home()

        opts = {
            "quiet": q,
            "no_warnings": q or not w,
            "outtmpl": str(path / "%(title)s.%(ext)s"),
            "concurrent_downloads": j,
            "concurrent_fragment_downloads": j,
            "extractor_retries": 3,
            "postprocessors": [],
            "keepvideo": self.applied["keep"],
        }

        if lf := self.applied["list_formats"]:
            opts["listformats"] = lf

        if fp := self.applied["ffmpeg_path"]:
            opts["ffmpeg_location"] = fp

        if r := self.applied["remote"]:
            opts["remote"] = ["ejs:npm" if r == "npm" else "ejs:github"]

        if not self.params.color:
            opts["color"] = "never"

        self._extras.add_cookies(opts)
        self._media.build_media_opts(opts, AUDIO_CODECS, VIDEO_CONTAINERS)

        self._extras.add_subtitles(opts, VIDEO_CONTAINERS)
        self._extras.merge_user_args(opts)

        return opts
