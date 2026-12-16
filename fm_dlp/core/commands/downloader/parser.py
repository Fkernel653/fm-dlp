from pathlib import Path

_ERRORS = (
    (
        UnicodeDecodeError,
        lambda s: f"File '{s}' is not UTF-8 encoded. Please save it as UTF-8.",
    ),
    (FileNotFoundError, lambda s: f"File not found: '{s}'"),
    (PermissionError, lambda s: f"Permission denied: Cannot read file '{s}'"),
    (IsADirectoryError, lambda s: f"Path is a directory, not a file: '{s}'"),
    (OSError, lambda s: "Error reading URL file: {e}"),
)


class URLParser:
    """Parse URLs from string or file."""

    def __init__(self, urls: str, quiet: bool):
        self.urls = urls
        self.quiet = quiet

    @staticmethod
    def _split(text: str) -> list[str]:
        return [u.strip() for u in text.replace(",", " ").split() if u.strip()]

    def parse(self) -> list[str]:
        """Parse URLs from string or file path."""
        if not self.urls:
            return []

        url_path = Path(self.urls)
        if url_path.is_file():
            return self._parse_url_file(url_path)

        return self._split(self.urls)

    def _parse_url_file(self, file_path: Path) -> list[str]:
        from ...io import echo, echo_error, info

        try:
            content = file_path.read_text(encoding="utf-8")
        except (
            UnicodeDecodeError,
            FileNotFoundError,
            PermissionError,
            IsADirectoryError,
            OSError,
        ) as e:
            msg = next(
                fn(self.urls) if exc is not OSError else fn(self.urls).format(e=e)
                for exc, fn in _ERRORS
                if isinstance(e, exc)
            )
            echo_error(msg)
            return []

        urls = [
            u
            for raw in content.splitlines()
            if (line := raw.strip()) and not line.startswith("#")
            for u in self._split(line)
        ]

        if not self.quiet:
            echo(info(f"Loaded {len(urls)} URLs from file: {self.urls}"))

        return urls
