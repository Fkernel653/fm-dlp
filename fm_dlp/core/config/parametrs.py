from typing import Any

from ..commands.downloader.params import DownloadParams
from ..io import echo, echo_error, success
from .manager import ConfigManager


class ParametersManager:
    """
    Manage download parameters stored in the [parameters] section
    of the configuration file.

    Attributes:
        quiet (bool): Suppress regular output (success/info) if True.
        warnings (bool): Show warning output if True.
        config_manager (ConfigManager): Underlying config manager.
        param_key (str): Config key for the parameters section.
    """

    def __init__(
        self,
        quiet: bool = False,
        warnings: bool = True,
        config_file: str | None = None,
    ):
        self.quiet = quiet
        self.warnings = warnings
        self.config_manager = ConfigManager(warnings=warnings, config_file=config_file)
        self.param_key = "parameters"

    def set_parameters(self, params: DownloadParams) -> bool:
        """
        Write download parameters to the [parameters] table,
        preserving an existing 'path' entry if present.
        """
        try:
            config = self.config_manager.load_config()
            existing = config.get(self.param_key, {})

            download_params: dict[str, Any] = {
                "codec": params.codec,
                "container": params.container,
                "kbps": params.kbps,
                "quality": params.quality,
                "jobs": params.jobs,
                "quiet": params.quiet,
                "warnings": params.warnings,
                "metadata": params.metadata,
                "keep": params.keep,
                "only_video": params.only_video,
                "playlist": params.playlist,
                "subtitles": params.subtitles,
                "subtitle_langs": params.subtitle_langs,
                "embed_subs": params.embed_subs,
                "auto_subs": params.auto_subs,
            }

            if params.ffmpeg_path:
                download_params["ffmpeg_path"] = params.ffmpeg_path

            if params.cookies:
                download_params["cookies"] = params.cookies

            if params.remote:
                download_params["remote"] = params.remote

            if "path" in existing:
                download_params["path"] = existing["path"]

            config[self.param_key] = download_params

            if not self.config_manager.update_config(config):
                echo_error(
                    f"Failed to write {self.config_manager.config_file}",
                )
                return False

            if not self.quiet:
                echo(success("Parameters have been successfully saved"))

            return True

        except OSError as e:
            echo_error(f"Failed to save configuration: {e}")
            return False

    def get_parameters(self) -> dict[str, Any]:
        """Retrieve download parameters from the [parameters] table."""
        if not self.config_manager.config_file.exists():
            return {}

        config = self.config_manager.load_config()
        return config.get(self.param_key, {})
