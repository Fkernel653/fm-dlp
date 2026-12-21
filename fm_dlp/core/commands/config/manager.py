import json
from pathlib import Path
from typing import Any

from ...io import warning


def get_config_dir(dir_name: str = "fm-dlp") -> Path:
    """Get the user configuration directory path based on the operating system."""
    import os
    import sys

    home = Path.home()

    if sys.platform == "win32":
        appdata = os.environ.get("LOCALAPPDATA") or os.environ.get("APPDATA")
        d = Path(appdata) if appdata else (home / "AppData" / "Local")
    elif sys.platform == "darwin":
        d = home / "Library" / "Application Support"
    else:
        xdg = os.environ.get("XDG_CONFIG_HOME")
        d = Path(xdg) if xdg else (home / ".config")

    return d / dir_name


CONFIG_FILE = get_config_dir() / "config.json"
PARAM_KEY = "parameters"
PATH_KEY = "path"


class ConfigManager:
    """
    Manage application configuration stored in a JSON file.

    Attributes:
        warnings (bool): Show warning output if True.
        config_file (Path): Resolved path to the JSON config file. Falls back
            to the platform-specific default when `config_file` is missing
            or not a `.json` file.
    """

    def __init__(self, warnings: bool = True, config_file: str | None = None):
        self.warnings = warnings
        c = config_file

        if c is None:
            self.config_file = CONFIG_FILE
        else:
            if not c.endswith(".json"):
                warning(
                    f"Config file '{c}' is not a .json file. Using default.",
                    self.warnings,
                )
                c = CONFIG_FILE
            else:
                c = Path(c).expanduser()
            self.config_file = c

    def load_config(self) -> dict[str, Any]:
        """Load and parse the JSON config. Returns {} if missing/corrupted."""
        c = self.config_file
        if not c.exists():
            return {}
        try:
            content = c.read_text("utf-8")
            data = json.loads(content)
            if not isinstance(data, dict):
                warning(f"Config file '{c}' is corrupted.", self.warnings)
                return {}
            return data
        except (json.JSONDecodeError, OSError):
            warning(f"Config file '{c}' is corrupted.", self.warnings)
            return {}

    def update_config(self, data: dict[str, Any]) -> bool:
        """Write `data` to the config file. Returns True on success."""
        try:
            self.config_file.parent.mkdir(parents=True, exist_ok=True)
            content = json.dumps(data, indent=2, ensure_ascii=False)
            self.config_file.write_text(content + "\n", "utf-8")
            return True
        except (PermissionError, OSError, TypeError):
            return False
