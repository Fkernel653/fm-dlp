from typing import Any

from ....codecs import VIDEO_CONTAINERS


class Executor:
    """Executor selection (CPU-bound vs I/O-bound)."""

    def __init__(self, applied: dict[str, Any]):
        self.applied = applied

    def get_executor(self) -> Any:
        from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

        j = self.applied["jobs"]

        if self.applied["only_video"] or self.applied["codec"] in VIDEO_CONTAINERS:
            return ProcessPoolExecutor(j)
        else:
            return ThreadPoolExecutor(j)
