from pathlib import Path

from ..io import echo, echo_error, success
from .manager import ConfigManager


class PathManager:
    """
    Manage the download path stored in the ``[parameters]`` section
    of the configuration file.

    Attributes:
        quiet (bool): Suppress console output if True.
        config_manager (ConfigManager): Underlying config manager.
        param_key (str): Config key for the parameters section.
        path_key (str): Config key for the download path.
    """

    def __init__(self, quiet: bool = False, config_file: str | None = None):
        self.quiet = quiet
        self.config_manager = ConfigManager(quiet=quiet, config_file=config_file)
        self.param_key = "parameters"
        self.path_key = "path"

    def set_path(self, path: str) -> None:
        """Validate and save the download path into the [parameters] table."""
        try:
            input_path = str(Path(path).expanduser().resolve())

            if not Path(input_path).is_dir():
                echo_error("Please enter the correct path!")
                return

            config = self.config_manager.load_config()
            params = config.setdefault(self.param_key, {})
            params[self.path_key] = input_path

            if not self.config_manager.update_config(config):
                echo_error(f"Failed to write {self.config_manager.config_file}")
                return

            if not self.quiet:
                echo(success("Configuration saved successfully"))

        except OSError as e:
            echo_error(f"Failed to save configuration: {e}")

    def get_path(self) -> str:
        """Retrieve the download path from the [parameters] table."""
        if not self.config_manager.config_file.exists():
            if not self.quiet:
                echo_error(
                    "Failed to find configuration file. Home directory is used!", False
                )
            return str(Path.home())

        data = self.config_manager.load_config()
        params = data.get(self.param_key, {})
        download_path = params.get(self.path_key)

        if not download_path or not Path(str(download_path)).is_dir():
            if not self.quiet:
                echo_error(
                    "Failed to find download path. Home directory is used!", False
                )
            return str(Path.home())

        return str(download_path)
