from typing import Any

from ...config import ParametersManager
from .params import DownloadParams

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


class DownloadConfig:
    """Configuration container for download settings."""

    def __init__(self, params: DownloadParams):
        self.params = params
        self.params_manager = ParametersManager(
            True, params.warnings, params.config_file
        )

    def apply_config(self) -> dict[str, Any]:
        """
        Apply saved configuration settings if requested and return parameters dict.

        If `use_config` is True, this method retrieves previously saved parameters
        from the configuration storage and merges them with the current instance
        values, giving priority to saved values. If `use_config` is False or no
        saved configuration exists, the current instance values are returned unchanged.

        Returns:
            dict[str, Any]: A dictionary containing the final parameters to be used
                for downloading. Keys include: codec, kbps, quality, jobs, quiet,
                metadata, keep, only_video, cookies, remote, subtitles,
                subtitle_langs, embed_subs, auto_subs, ytdlp_args.
        """
        conf = self.params_manager.get_parameters() if self.params.use_config else {}
        return {f: conf.get(f, getattr(self.params, f)) for f in _FIELDS}

    def save_config(self) -> None:
        """
        Save current download settings to the persistent configuration file.

        This method persists the current instance parameters (codec, quality, jobs,
        subtitles, etc.) to the user's configuration storage so they can be reused
        in future sessions via the `--use-config` option. The method is only executed
        if the `save` flag is True.

        Returns:
            bool: True if configuration was saved successfully or if `save` is False
                (no operation needed), False if an error occurred during saving.
        """
        if self.params.save:
            self.params_manager.set_parameters(self.params)
