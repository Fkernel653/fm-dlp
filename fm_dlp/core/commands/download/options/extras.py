from typing import Any


class Extras:
    """Auxiliary steps of OptionsBuilder."""

    def __init__(self, applied: dict[str, Any]):
        self.applied = applied

    def add_cookies(self, opts: dict[str, Any]) -> None:
        """Configure cookie file, browser cookies, or warn on invalid path."""
        c = self.applied["cookies"]
        if not c:
            return

        from pathlib import Path

        c_path = Path(c)
        if c_path.is_file():
            opts["cookiefile"] = str(c_path)
        elif c_path.is_dir():
            from ....io import error

            error(f"Path exists but is not a file: {c_path}")
        else:
            opts["cookiesfrombrowser"] = (c,)

    def add_subtitles(self, opts: dict[str, Any]) -> None:
        """Enable subtitle download/embedding according to applied options."""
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

    def merge_user_args(self, opts: dict[str, Any]) -> None:
        """Merge user-supplied yt-dlp args into opts, extending postprocessors."""
        a = self.applied["ytdlp_args"]
        if not a:
            return

        import ast

        a = ast.literal_eval(a)

        for k, v in a.items():
            if k == "postprocessors":
                existing = opts.get(k, [])
                if isinstance(v, list):
                    existing.extend(v)
                else:
                    existing.append(v)
                opts[k] = existing
            else:
                opts[k] = v
