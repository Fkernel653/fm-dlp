from typing import Any

from ...io import BOLD_CYAN, BOLD_RED, BOLD_WHITE, GRAY, RESET


class ResultFormatter:
    """Format search results with optional metadata and colors."""

    def __init__(self, color: bool):
        self.color = color
        self._c = {
            "bc": BOLD_CYAN if color else "",
            "br": BOLD_RED if color else "",
            "bw": BOLD_WHITE if color else "",
            "g": GRAY if color else "",
            "w": "\033[0;37m" if color else "",
            "r": RESET if color else "",
        }

    @staticmethod
    def fmt_views(v: str | int | None) -> str:
        """Format view count with commas, or 'N/A' if None."""
        if v is None:
            return "N/A"
        if isinstance(v, str):
            return v
        return f"{int(float(v)):,}"

    @staticmethod
    def fmt_duration(d: str | float | None) -> str:
        """Format duration seconds as MM:SS or HH:MM:SS, or 'N/A' if None."""
        if d is None:
            return "N/A"

        d_str = str(d)
        if ":" in d_str:
            return d_str

        h, remainder = divmod(int(d), 3600)
        m, s = divmod(remainder, 60)
        return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"

    @staticmethod
    def extract_artist(item: dict[str, Any]) -> str:
        """Return first artist name from a ytmusicapi item, or 'N/A'."""
        artists = item.get("artists", [])
        if not artists or not isinstance(artists, list):
            return "N/A"
        first = artists[0]
        if isinstance(first, dict):
            return first.get("name", "N/A")
        return str(first) if first else "N/A"

    def fmt_result(
        self,
        num: int,
        title: str,
        artist: str,
        url: str,
        is_yt_video: bool,
        is_track: bool,
        **kwargs: str | dict[str, str | int | float],
    ) -> str:
        """Format one search result as a colorized tree-like block."""
        c = self._c
        w, g = c["w"], c["g"]

        tree = f"    {g}├─"
        corner = f"    {g}└─"
        sep = f" {g}│{w} "
        div = f"       {g}{'─' * 50}{c['r']}\n"

        lines = [f"\n{c['bc']}{num}. {c['bw']}{title}"]
        views = str(kwargs.get("views", "N/A"))
        dur = str(kwargs.get("duration", "N/A"))

        if is_yt_video:
            lines += [f"{tree} {w + artist}", f"{tree} {w + views}{sep}{w + dur}"]
        elif is_track:
            album = str(kwargs.get("album", "N/A"))
            lines += [
                f"{tree} {w + album}",
                f"{tree} {w + artist}",
                f"{tree} {w + views}{sep}{w + dur}",
            ]
        else:
            year = str(kwargs.get("year", "N/A"))
            lines += [f"{tree} {w + artist}", f"{tree} {w + year}"]

        lines += [f"{corner} {c['br']}{url}", div]
        return "\n".join(lines)
