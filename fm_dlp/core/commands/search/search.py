from collections.abc import Generator


class Search:
    """
    Unified search facade over YouTube and YouTube Music providers.

    Delegates to YouTubeProvider or YouTubeMusicProvider based on `yt_video`.
    Handles errors, colors, and result formatting.

    Args:
        query (str): Search query.
        limit (int): Max results.
        yt_video (bool): Search YouTube if True, YouTube Music otherwise.
        album (bool): Search albums/playlists if True, tracks otherwise.
        raw (bool): Emit raw dicts instead of formatted strings.
        only_url (bool): Emit URLs only.
        color (bool): Enable ANSI colors.
    """

    def __init__(
        self,
        query: str,
        limit: int,
        yt_video: bool,
        album: bool,
        raw: bool,
        only_url: bool,
        color: bool,
    ):
        self.query = query
        self.limit = limit
        self.yt_video = yt_video
        self.raw = raw
        self.only_url = only_url
        self.is_track = not album
        self.color = color

    def search(self) -> Generator[str, None, None] | str:
        """Run search via the selected provider, handling errors gracefully."""
        if self.yt_video:
            try:
                from .providers.youtube import YouTubeProvider

                yt = YouTubeProvider(self.color)
                yield from yt.search(
                    self.query,
                    self.limit,
                    self.is_track,
                    self.raw,
                    self.only_url,
                )
            except Exception:
                return
        else:
            try:
                from .providers.ytmusic import YouTubeMusicProvider

                ytm = YouTubeMusicProvider(self.color)
                yield from ytm.search(
                    self.query,
                    self.limit,
                    self.is_track,
                    self.raw,
                    self.only_url,
                )
            except Exception as e:
                from ...io import error

                yield error(str(e), False)
