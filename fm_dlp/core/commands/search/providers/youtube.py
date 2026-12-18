from typing import Any

from .base import BaseProvider


class YouTubeProvider(BaseProvider):
    """
    Search provider for YouTube videos and playlists using yt-dlp.

    Uses yt-dlp's `extract_flat` mode to perform efficient searches without
    downloading any content. Supports searching for videos (`is_track=True`)
    and playlists (`is_track=False`). Results include standard YouTube
    metadata: title, channel, view count, duration, and video ID.
    """

    @staticmethod
    def _ytdl_opts() -> dict[str, Any]:
        return {
            "quiet": True,
            "extract_flat": True,
            "cachedir": False,
            "extractor_retries": 0,
            "extractor_args": {
                "youtube": {
                    "player_client": ["web", "ios"],
                    "player_skip": ["configs", "js", "webpage", "authcheck"],
                },
            },
        }

    def _build_search_query(self, query: str, limit: int, is_track: bool) -> str:
        type = "video" if is_track else "playlist"
        return f"ytsearch{limit}:{type}:{query}"

    def _extract_results(self, query: str, limit: int, is_track: bool) -> list[Any]:
        from yt_dlp import YoutubeDL

        with YoutubeDL(self._ytdl_opts()) as ydl:  # pyright: ignore[reportArgumentType]
            info = ydl.extract_info(
                self._build_search_query(query, limit, is_track), download=False
            )
            return info.get("entries", [])  # pyright: ignore[reportReturnType]

    def _extract_url(self, entry: dict[str, Any], is_track: bool) -> str:
        return f"https://youtu.be/{entry.get('id')}"

    def _fmt_entry(self, entry: dict[str, Any], num: int, is_track: bool) -> str | None:
        return self.formatter.fmt_result(
            num,
            entry.get("title", "N/A"),
            entry.get("channel", "N/A"),
            self._extract_url(entry, is_track),
            True,
            is_track,
            views=self.formatter.fmt_views(entry["view_count"]),
            duration=self.formatter.fmt_duration(entry["duration"]),
        )

    def _get_empty_message(self, query: str, is_track: bool) -> str:
        from ....io import error

        return error(f"No videos matching '{query}'", False)
