from dataclasses import fields
from typing import Any

from ..config.parametrs import _FIELDS, ParametersManager
from .params import DownloadParams


class DownloadConfig:
    """Configuration container for download settings."""

    def __init__(self, params: DownloadParams):
        self.params = params
        self.manager = ParametersManager(True, params.warnings, params.config_file)

    def apply_config(self) -> dict[str, Any]:
        """Return final params, merging saved config (if use_config) with instance values."""
        conf = self.manager.get_parameters() if self.params.use_config else {}
        applied = {f.name: getattr(self.params, f.name) for f in fields(DownloadParams)}
        applied.update({f: conf[f] for f in _FIELDS if f in conf})
        return applied

    def save_config(self) -> None:
        """Persist current params to config storage when --save is set."""
        if self.params.save:
            self.manager.set_parameters(self.params)
