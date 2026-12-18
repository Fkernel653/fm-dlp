from typing import Any

from ..commands.downloader.params import DownloadParams
from ..io import error, success
from .manager import PARAM_KEY, ConfigManager

_FIELDS = (
    "codec",
    "container",
    "kbps",
    "quality",
    "jobs",
    "quiet",
    "warnings",
    "metadata",
    "keep",
    "ffmpeg_path",
    "only_video",
    "playlist",
    "cookies",
    "remote",
    "subtitles",
    "subtitle_langs",
    "embed_subs",
    "auto_subs",
    "ytdlp_args",
)


class ParametersManager:
    """
    Manage download parameters stored in the [parameters] section
    of the configuration file.

    Attributes:
        quiet (bool): Suppress regular output (success/info) if True.
        warnings (bool): Show warning output if True.
        manager (ConfigManager): Underlying config manager.
    """

    def __init__(
        self,
        quiet: bool = False,
        warnings: bool = True,
        config_file: str | None = None,
    ):
        self.quiet = quiet
        self.manager = ConfigManager(warnings, config_file)

    def set_parameters(self, params: DownloadParams) -> bool:
        """Write download parameters to the `[parameters]` table."""
        try:
            config = self.manager.load_config()
            existing = config.get(PARAM_KEY, {})

            download_params = {f: getattr(params, f) for f in _FIELDS}

            if "path" in existing:
                download_params["path"] = existing["path"]

            config[PARAM_KEY] = download_params

            if not self.manager.update_config(config):
                error(
                    f"Failed to write {self.manager.config_file}",
                )
                return False

            success("Parameters have been successfully saved", self.quiet)

            return True

        except OSError as e:
            error(f"Failed to save configuration: {e}")
            return False

    def get_parameters(self) -> dict[str, Any]:
        """Retrieve download parameters from the [parameters] table."""
        if not self.manager.config_file.exists():
            return {}

        config = self.manager.load_config()
        return config.get(PARAM_KEY, {})
