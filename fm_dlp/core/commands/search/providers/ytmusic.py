from typing import Any

from .base import BaseProvider


class YouTubeMusicProvider(BaseProvider):
    """
    Search provider for YouTube Music tracks and albums using ytmusicapi.

    Uses the ytmusicapi library to search YouTube Music's catalog:
    - Tracks (songs) include: title, artist(s), album, view count, duration
    - Albums include: title, artist(s), year, playlist ID
    Both result types include a URL to the content on music.youtube.com.
    """

    def _extract_results(self, query: str, limit: int, is_track: bool) -> list[Any]:
        from ytmusicapi import YTMusic

        type = "songs" if is_track else "albums"
        return YTMusic().search(query=query, limit=limit, filter=type)

    def _extract_url(self, entry: dict[str, Any], is_track: bool) -> str:
        base_u = "https://music.youtube.com"
        if is_track:
            return f"{base_u}/watch?v={entry.get('videoId')}"
        return f"{base_u}/playlist?list={entry.get('playlistId')}"

    def _fmt_entry(self, entry: dict[str, Any], num: int, is_track: bool) -> str | None:
        if is_track:
            return self.formatter.fmt_result(
                num,
                entry.get("title", "N/A"),
                self.formatter.extract_artist(entry),
                self._extract_url(entry, is_track),
                False,
                True,
                album=entry.get("album", {}).get("name", "N/A"),
                views=self.formatter.fmt_views(entry["views"]),
                duration=self.formatter.fmt_duration(entry["duration"]),
            )
        return self.formatter.fmt_result(
            num,
            entry.get("title", "N/A"),
            self.formatter.extract_artist(entry),
            self._extract_url(entry, is_track),
            False,
            False,
            year=entry.get("year", "N/A"),
        )

    def _get_empty_message(self, query: str, is_track: bool) -> str:
        from ....io import error

        type = "tracks" if is_track else "albums"
        return error(f"No {type} found for '{query}'", False)
