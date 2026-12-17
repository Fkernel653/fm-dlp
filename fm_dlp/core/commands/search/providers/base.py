from abc import ABC, abstractmethod
from collections.abc import Generator
from typing import Any

from ..formatters import ResultFormatter


class BaseProvider(ABC):
    """
    Abstract base class for search providers (YouTube and YouTube Music).

    Provides a generic search workflow with template methods that concrete
    providers must implement:
    1. Search extraction via `_extract_results`
    2. Entry formatting via `_fmt_entry`
    3. URL extraction via `_extract_url`
    4. Empty result handling via `_get_empty_message`

    The `search` method orchestrates the common flow: fetch results, filter
    invalid entries, and yield formatted output or raw data based on flags.
    """

    def __init__(self, color: bool):
        self.formatter = ResultFormatter(color)

    @abstractmethod
    def _extract_results(self, query: str, limit: int, is_track: bool) -> list[Any]:
        """Extract search results from provider."""

    @abstractmethod
    def _fmt_entry(self, entry: dict[str, Any], num: int, is_track: bool) -> str | None:
        """Format a single search entry."""

    @abstractmethod
    def _extract_url(self, entry: dict[str, Any], is_track: bool) -> str | None:
        """Extract URL from search entry."""

    @abstractmethod
    def _get_empty_message(self, query: str, is_track: bool) -> str:
        """Get message when no results found."""

    def search(
        self,
        query: str,
        limit: int,
        is_track: bool,
        raw: bool,
        only_url: bool,
    ) -> Generator[str, None, None]:
        """
        Generic search method that handles common logic across providers.
        """
        results = self._extract_results(query, limit, is_track)

        if not results:
            yield self._get_empty_message(query, is_track)
            return

        from itertools import islice

        if raw:
            for entry in islice(results, limit):
                yield str(entry) + "\n"
            return

        for num, entry in enumerate(islice(results, limit), 1):
            url = self._extract_url(entry, is_track)
            if not url:
                continue
            if only_url:
                yield url
            elif formatted := self._fmt_entry(entry, num, is_track):
                yield formatted
