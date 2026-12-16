from typing import Any


class Extras:
    """Auxiliary steps of OptionsBuilder."""

    def __init__(self, applied: dict[str, Any]):
        self.applied = applied

    def add_cookies(self, opts: dict[str, Any]) -> None:
        cookies = self.applied["cookies"]
        if not cookies:
            return

        from pathlib import Path

        cookie_path = Path(cookies)
        if cookie_path.is_file():
            opts["cookiefile"] = str(cookie_path)
        elif cookie_path.is_dir():
            from ....io import echo_error

            echo_error(f"Path exists but is not a file: {cookie_path}")
        else:
            opts["cookiesfrombrowser"] = (cookies,)

    def add_subtitles(self, opts: dict[str, Any]) -> None:
        if not self.applied["subtitles"]:
            return
        opts["writesubtitles"] = True
        opts["subtitleslangs"] = [
            s.strip() for s in self.applied["subtitle_langs"].split(",") if s.strip()
        ]
        opts["writeautomaticsub"] = self.applied["auto_subs"]

        if self.applied["embed_subs"]:
            from ....codecs import VIDEO_CONTAINERS

            codec_is_video = (
                self.applied["codec"] in VIDEO_CONTAINERS or self.applied["only_video"]
            )
            if not codec_is_video:
                return

            opts["embedsubtitles"] = True
            opts.setdefault("postprocessors", []).append({"key": "FFmpegEmbedSubtitle"})
