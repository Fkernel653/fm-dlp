from pathlib import Path
from typing import Any

from ..io import echo, warning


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


CONFIG_FILE = get_config_dir() / "config.toml"


class ConfigManager:
    """
    Manage application configuration stored in a TOML file.

    Attributes:
        warnings (bool): Show warning output if True.
        config_file (Path): Resolved path to the TOML config file. Falls back
            to the platform-specific default when ``config_file`` is missing
            or not a ``.toml`` file.
    """

    def __init__(self, warnings: bool = True, config_file: str | None = None):
        self.warnings = warnings
        c = config_file

        if c is None:
            self.config_file = CONFIG_FILE
        else:
            if not c.endswith(".toml"):
                if self.warnings:
                    echo(
                        warning(
                            f"Config file '{c}' is not a .toml file. Using default."
                        )
                    )
                c = CONFIG_FILE
            else:
                c = Path(c).expanduser()
            self.config_file = c

    def load_config(self) -> dict[str, Any]:
        """Load and parse the TOML config. Returns {} if missing/corrupted."""
        import tomllib

        if not self.config_file.exists():
            return {}
        try:
            content = self.config_file.read_text("utf-8")
            return tomllib.loads(content)
        except (tomllib.TOMLDecodeError, OSError):
            if self.warnings:
                echo(warning("Config file is corrupted."))
            return {}

    def update_config(self, data: dict[str, Any]) -> bool:
        """Write ``data`` to the config file. Returns True on success."""
        try:
            self.config_file.parent.mkdir(parents=True, exist_ok=True)
            toml_content = TOMLSerializer.dumps(data)
            self.config_file.write_text(toml_content, "utf-8")
            return True
        except (PermissionError, OSError):
            return False


class TOMLSerializer:
    """
    Serializes Python dictionaries to TOML format.
    """

    @classmethod
    def dumps(cls, data: dict[str, Any]) -> str:
        """
        Serialize a dictionary to a TOML string.
        """
        lines = []
        for k, v in data.items():
            if isinstance(v, dict):
                lines.append(f"[{k}]")
                for sub_key, sub_value in v.items():
                    lines.append(f"{sub_key} = {cls._value_to_str(sub_value)}")
            else:
                lines.append(f"{k} = {cls._value_to_str(v)}")
            lines.append("")
        return "\n".join(lines)

    @classmethod
    def _value_to_str(cls, value: Any) -> str:
        if value is None:
            return '""'
        if isinstance(value, str):
            return f'"{value}"'
        elif isinstance(value, bool):
            return "true" if value else "false"
        elif isinstance(value, dict):
            items = []
            for k, v in value.items():
                key_str = f'"{k}"' if not isinstance(k, str) else k
                items.append(f"{key_str} = {cls._value_to_str(v)}")
            return f"{{ {', '.join(items)} }}"
        return str(value)
