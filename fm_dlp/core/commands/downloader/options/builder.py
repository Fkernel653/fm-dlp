from pathlib import Path
from typing import Any

from ....config.params import ConfigParams
from ....config.path import PathManager
from ..params import DownloadParams
from .extras import Extras
from .media import Media


class OptionsBuilder:
    """Build yt-dlp options dictionary from DownloadParams."""

    def __init__(self, params: DownloadParams, applied: dict[str, Any]):
        self.params = params
        self.applied = applied

        self.codec = self.applied["codec"]

        self._media = Media(self.applied)
        self._extras = Extras(self.applied)

    def build(self) -> dict[str, Any]:
        """
        Build a complete yt-dlp options dictionary for the download.

        Reads all settings from the resolved config (DownloadConfig), so
        defaults, config-file overrides, and CLI values are already merged
        before this method is called.
        """
        config_params = ConfigParams(True, self.params.color, self.params.config_file)
        path = Path(PathManager(params=config_params).get_path())

        quiet, jobs = self.applied["quiet"], self.applied["jobs"]

        base_opts: dict[str, Any] = {
            "quiet": quiet,
            "no_warnings": quiet,
            "outtmpl": str(path / "%(title)s.%(ext)s"),
            "concurrent_downloads": jobs,
            "concurrent_fragment_downloads": jobs,
            "extractor_retries": 3,
            "postprocessors": [],
            "keepvideo": self.applied["keep"],
        }

        if self.applied["ffmpeg_path"]:
            base_opts["ffmpeg_location"] = self.applied["ffmpeg_path"]

        if self.applied["remote"]:
            remote = "ejs:npm" if self.applied["remote"] == "npm" else "ejs:github"
            base_opts["remote"] = [remote]

        if not self.params.color:
            base_opts["color"] = "never"

        self._extras.add_cookies(base_opts)

        if self.applied["only_video"]:
            self._media.build_video_opts(base_opts)
        else:
            self._media.build_audio_opts(base_opts)

        self._extras.add_subtitles(base_opts)
        self._merge_user_args(base_opts)

        return base_opts

    def _merge_user_args(self, opts: dict[str, Any]) -> None:
        user_args = self.applied["ytdlp_args"]
        if not user_args:
            return

        for key, value in user_args.items():
            if key == "postprocessors":
                existing = opts.get("postprocessors", [])
                if isinstance(value, list):
                    existing.extend(value)
                else:
                    existing.append(value)
                opts["postprocessors"] = existing
            else:
                opts[key] = value
