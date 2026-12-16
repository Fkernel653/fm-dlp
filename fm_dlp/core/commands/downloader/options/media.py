from typing import Any

from ....codecs import AUDIO_CODECS, VIDEO_CONTAINERS


class Media:
    """Media-related steps of OptionsBuilder (format + postprocessors)."""

    def __init__(self, applied: dict[str, Any]):
        self.applied = applied
        self.codec = applied["codec"]
        self.container = applied["container"]

    def _parse_quality(self) -> str | None:
        q = self.applied["quality"]
        if q is None:
            return

        if q == "best":
            return "bestvideo"
        elif q == "worst":
            return "worstvideo"
        elif q.isdigit():
            return f"bestvideo[height<={q}]"
        elif q.endswith("p") and q[:-1].isdigit():
            return f"bestvideo[height<={q[:-1]}]"
        return

    def _add_convertor(self, opts: dict[str, Any], fmt: str) -> None:
        opts["postprocessors"].append(
            {"key": "FFmpegVideoConvertor", "preferedformat": fmt}
        )

    def build_media_opts(self, opts: dict[str, Any]) -> None:
        quality = self._parse_quality()
        is_audio = self.codec in AUDIO_CODECS
        is_container = self.container in VIDEO_CONTAINERS

        if self.applied["only_video"]:
            opts["format"] = quality
            if is_container:
                self._add_convertor(opts, self.container)
        elif is_audio and not is_container:
            self._build_only_audio(opts)
        elif is_container:
            opts["format"] = f"{quality}+bestaudio/best"
            self._add_convertor(opts, self.container if not is_audio else self.codec)

    def _build_only_audio(self, opts: dict[str, Any]) -> None:
        opts["format"] = "bestaudio/best"
        opts["postprocessors"].append(
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": self.codec,
                "preferredquality": str(self.applied["kbps"]),
            }
        )
        if self.applied["metadata"]:
            opts["postprocessors"].extend(
                [{"key": "FFmpegMetadata"}, {"key": "EmbedThumbnail"}]
            )
            opts["embedmetadata"] = True
            opts["writethumbnail"] = True
