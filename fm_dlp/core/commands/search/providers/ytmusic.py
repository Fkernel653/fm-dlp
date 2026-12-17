from typing import Any

from ....io import error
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

        search_type = "songs" if is_track else "albums"
        return YTMusic().search(query=query, limit=limit, filter=search_type)

    def _extract_url(self, entry: dict[str, Any], is_track: bool) -> str:
        if is_track:
            return f"https://music.youtube.com/watch?v={entry.get('videoId')}"
        return f"https://music.youtube.com/playlist?list={entry.get('playlistId')}"

    def _fmt_entry(self, entry: dict[str, Any], num: int, is_track: bool) -> str | None:
        if is_track:
            return self.formatter.fmt_result(
                num=num,
                title=entry.get("title", "N/A"),
                artist=self.formatter.extract_artist(entry),
                album=entry.get("album", {}).get("name", "N/A"),
                url=self._extract_url(entry, is_track),
                is_yt_video=False,
                is_track=True,
                views=self.formatter.fmt_views(entry.get("views")),
                duration=self.formatter.fmt_duration(entry.get("duration")),
            )
        return self.formatter.fmt_result(
            num=num,
            title=entry.get("title", "N/A"),
            artist=self.formatter.extract_artist(entry),
            url=self._extract_url(entry, is_track),
            is_yt_video=False,
            is_track=False,
            year=entry.get("year", "N/A"),
        )

    def _get_empty_message(self, query: str, is_track: bool) -> str:
        result_type = "tracks" if is_track else "albums"
        return error(f"No {result_type} found for '{query}'")
