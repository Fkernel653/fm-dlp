from typing import Any

from ....codecs import (
    AUDIO_CODECS,
    VIDEO_CONTAINER_AUDIO_MAP,
    VIDEO_CONTAINERS,
)


class Media:
    """Media-related steps of OptionsBuilder (format + postprocessors)."""

    def __init__(self, applied: dict[str, Any]):
        self.applied = applied
        self.codec = applied["codec"]

    def _parse_quality(self) -> str:
        q = self.applied["quality"]

        if q == "best":
            return "bestvideo"
        elif q == "worst":
            return "worstvideo"
        elif q.isdigit():
            return f"bestvideo[height<={q}]"
        elif q.endswith("p") and q[:-1].isdigit():
            return f"bestvideo[height<={q[:-1]}]"

        return q

    def build_video_opts(self, opts: dict[str, Any]) -> None:
        opts["format"] = self._parse_quality()

        if self.codec in VIDEO_CONTAINERS:
            opts["postprocessors"].append(
                {
                    "key": "FFmpegVideoConvertor",
                    "preferedformat": self.codec,
                }
            )

    def build_audio_opts(self, opts: dict[str, Any]) -> None:
        if self.codec in AUDIO_CODECS:
            self._build_audio_only_opts(opts)
        elif self.codec in VIDEO_CONTAINERS:
            self._build_video_with_audio_opts(opts)

    def _build_audio_only_opts(self, opts: dict[str, Any]) -> None:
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
                [
                    {"key": "FFmpegMetadata"},
                    {"key": "EmbedThumbnail"},
                ]
            )
            opts["embedmetadata"] = True
            opts["writethumbnail"] = True

    def _build_video_with_audio_opts(self, opts: dict[str, Any]) -> None:
        audio_ext = VIDEO_CONTAINER_AUDIO_MAP[self.codec]

        opts["format"] = f"{self._parse_quality()}+bestaudio[ext={audio_ext}]/best"

        opts["postprocessors"].append(
            {
                "key": "FFmpegVideoConvertor",
                "preferedformat": self.codec,
            }
        )
