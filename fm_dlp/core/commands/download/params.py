from dataclasses import dataclass


@dataclass
class DownloadParams:
    """
    Data container for all download configuration parameters.

    Aggregates settings for a download: URL, format preferences (codec, bitrate,
    quality), output handling (path, keep, save), and authentication (cookies).

    Attributes:
        url: Target URL.
        codec: Audio codec (mp3, aac, flac, m4a, flac, opus, vorbis, wav, alac).
        container: Video container (mp4, mov, mkv, webm, avi, flv).
        video_codec: Video codec (e.g. av01, vp9.2, vp9, h265, h264, vp8, h263, theora or other).
        kbps: Audio bitrate in kbps.
        quality: Video quality preset (e.g., '1080p', '720p', 'best').
        jobs: Number of concurrent download workers.
        quiet: Suppress console output if True.
        warnings: Suppress yt-dlp warnings if False.
        metadata: Embed tags and thumbnails if True.
        list_formats: View available audio/video formats if True (without download).
        keep: Keep intermediate files after download if True.
        save: Persist configuration for future use if True.
        use_config: Load settings from config file if True.
        path: Output directory path.
        ffmpeg_path: The way binary file FFmpeg
        config_file: Custom path to the TOML config file. If None, the platform-specific default is used.
        only_video: Download video only (skip audio extraction) if True.
        playlist: Expand playlist URLs into individual video URLs if True.
        cookies: Path to Netscape-format cookies file (optional).
        remote: Remote destination path for uploads (optional).
        color: Enable colored console output if True.
        subtitles: Download subtitles if True.
        subtitle_langs: Comma-separated subtitle language codes (e.g. 'en,ru').
        auto_subs: Include auto-generated subtitles if True.
        ytdlp_args: Additional raw yt-dlp CLI-style arguments (optional).
    """

    url: str
    codec: str
    container: str
    video_codec: str
    kbps: int
    quality: str
    jobs: int
    quiet: bool
    warnings: bool
    metadata: bool
    list_formats: bool
    keep: bool
    save: bool
    use_config: bool
    path: str | None
    ffmpeg_path: str | None
    config_file: str | None
    only_video: bool
    playlist: bool
    cookies: str | None
    remote: str | None
    subtitles: bool
    subtitle_langs: str | None
    auto_subs: bool
    color: bool
    ytdlp_args: str | None
