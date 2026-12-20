from pathlib import Path

from ...io import error, success, warning
from .manager import PARAM_KEY, PATH_KEY, ConfigManager


class PathManager:
    """
    Manage the download path stored in the ``[parameters]`` section
    of the configuration file.

    Attributes:
        quiet (bool): Suppress regular output (success/info) if True.
        warnings (bool): Show warning output if True.
        config_manager (ConfigManager): Underlying config manager.
    """

    def __init__(
        self,
        quiet: bool = False,
        warnings: bool = True,
        config_file: str | None = None,
    ):
        self.quiet = quiet
        self.warnings = warnings
        self.config_manager = ConfigManager(warnings, config_file)

    def set_path(self, path: str) -> None:
        """Validate and save the download path into the [parameters] table."""
        try:
            input_path = str(Path(path).expanduser().resolve())

            if not Path(input_path).is_dir():
                error("Please enter the correct path!")

            config = self.config_manager.load_config()
            params = config.setdefault(PARAM_KEY, {})
            params[PATH_KEY] = input_path

            if not self.config_manager.update_config(config):
                error(f"Failed to write {self.config_manager.config_file}")

            success("Configuration saved successfully", self.quiet)

        except OSError as e:
            error(f"Failed to save configuration: {e}")

    def get_path(self) -> str:
        """Retrieve the download path from the [parameters] table."""
        home = str(Path.home())

        if not self.config_manager.config_file.exists():
            warning(
                "Failed to find configuration file. Home directory is used!",
                self.warnings,
            )
            return home

        download_path = (
            self.config_manager.load_config().get(PARAM_KEY, {}).get(PATH_KEY)
        )

        if not download_path or not Path(str(download_path)).is_dir():
            warning(
                "Failed to find download path. Home directory is used!", self.warnings
            )
            return home

        return str(download_path)
