from typing import Any


class Media:
    """Media-related steps of OptionsBuilder (format + postprocessors)."""

    def __init__(self, applied: dict[str, Any]):
        self.applied = applied
        self.codec = applied["codec"]
        self.container = applied["container"]

    def build_media_opts(self, opts, AUDIO_CODECS, VIDEO_CONTAINERS):
        """Building options designed for media"""
        q = self._parse_quality()
        is_audio = self.codec in AUDIO_CODECS
        is_container = self.container in VIDEO_CONTAINERS
        only_video = self.applied["only_video"]
        has_vcodec = self._has_vcodec()

        if not (only_video or is_container or has_vcodec):
            if is_audio:
                self._build_only_audio(opts)
            return

        video = self._with_vcodec(q)
        if is_container:
            video = f"{video}[container={self.container}]/{video}"

        if only_video:
            opts["format"] = video
        elif is_audio:
            opts["format"] = (
                f"{video}+bestaudio[acodec={self.codec}]/{video}+bestaudio/best"
            )
        else:
            opts["format"] = f"{video}+bestaudio/best"

        if is_container:
            self._add_convertor(opts, self.container)

    def _parse_quality(self) -> str | None:
        q = self.applied["quality"]
        if not q:
            return
        if q == "best":
            return "bestvideo"
        if q == "worst":
            return "worstvideo"
        if q.isdigit():
            return f"bestvideo[height<={q}]"
        if q.endswith("p") and q[:-1].isdigit():
            return f"bestvideo[height<={q[:-1]}]"

    def _has_vcodec(self) -> bool:
        vc = self.applied["video_codec"]
        return bool(vc) and vc.lower() not in ("any", "best")

    def _with_vcodec(self, selector: str | None) -> str:
        base = selector or "bestvideo"
        if not self._has_vcodec():
            return base
        return f"{base}[vcodec={self.applied['video_codec']}]"

    def _add_convertor(self, opts, fmt: str) -> None:
        opts["postprocessors"].append(
            {"key": "FFmpegVideoConvertor", "preferedformat": fmt}
        )

    def _build_only_audio(self, opts) -> None:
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
