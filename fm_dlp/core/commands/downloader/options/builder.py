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
        """
        Build a complete yt-dlp options dictionary for the download.

        Reads all settings from the resolved config (DownloadConfig), so
        defaults, config-file overrides, and CLI values are already merged
        before this method is called.
        """
        from ....config.path import PathManager

        download_path = Path(
            self.params.path
            or PathManager(
                True, self.params.warnings, self.params.config_file
            ).get_path()
        )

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

        base_opts: dict[str, Any] = {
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
            remote = "ejs:npm" if r == "npm" else "ejs:github"
            base_opts["remote"] = [remote]

        if not self.params.color:
            base_opts["color"] = "never"

        self._extras.add_cookies(base_opts)
        self._media.build_media_opts(base_opts)

        self._extras.add_subtitles(base_opts)
        self._merge_user_args(base_opts)

        return base_opts

    def _merge_user_args(self, opts: dict[str, Any]) -> None:
        args = self.applied["ytdlp_args"]
        if not args:
            return

        for k, v in args.items():
            if k == "postprocessors":
                existing = opts.get(k, [])
                if isinstance(v, list):
                    existing.extend(v)
                else:
                    existing.append(v)
                opts[k] = existing
            else:
                opts[k] = v
