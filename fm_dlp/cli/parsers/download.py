def create_download_parser(subparsers):
    download_parser = subparsers.add_parser(
        "download",
        help="Download audio or video content from supported platforms",
        description="Download audio or video content from supported platforms",
    )
    add_arg = download_parser.add_argument

    add_arg(
        "url",
        type=str,
        help="Single URL or comma/space-separated list of URLs. Can also be a path to a text file containing URLs (one per line).",
    )

    from fm_dlp.core.commands.download.options.codecs import (
        AUDIO_CODECS,
        VIDEO_CONTAINERS,
    )

    add_arg(
        "-c",
        "--codec",
        type=str,
        choices=AUDIO_CODECS,
        help="Audio codec.",
    )
    add_arg(
        "-cc",
        "--container",
        type=str,
        choices=VIDEO_CONTAINERS,
        help="Video container.",
    )
    add_arg(
        "-K",
        "--kbps",
        type=int,
        choices=(64, 128, 192, 256, 320),
        help="Audio bitrate in kbps. Higher bitrate = better quality but larger file size",
    )
    add_arg(
        "-Q",
        "--quality",
        type=str,
        help="Video quality preset: best, worst, 2160p, 1440p, 1080p, 720p, 480p, 360p, 240p, 144p, or custom height (e.g., 720).",
    )

    import os

    cpu = os.cpu_count() or 1
    default_j = min(5, cpu)

    add_arg(
        "-j",
        "--jobs",
        type=int,
        choices=range(1, cpu + 1),
        default=default_j,
        metavar=f"1-{cpu}" if cpu > 1 else "1",
        help=f"Maximum number of concurrent downloads. Increase for faster batch downloads. Default: {default_j}",
    )
    add_arg(
        "-q",
        "--quiet",
        action="store_true",
        help="Suppress yt-dlp output messages. Errors will still be shown.",
    )
    add_arg(
        "--no-warnings",
        action="store_false",
        dest="warnings",
        help="Suppress yt-dlp warnings. Errors will still be shown.",
    )
    add_arg(
        "--no-metadata",
        action="store_false",
        dest="metadata",
        help="Disable embedding metadata (title, artist, album) and thumbnail into audio files.",
    )
    add_arg(
        "-k",
        "--keep",
        action="store_true",
        help="Keep the original downloaded file after conversion/post-processing. Useful when you want to retain both the original and converted versions.",
    )
    add_arg("-s", "--save", action="store_true", help="Saving settings (except URL)")
    add_arg(
        "-u",
        "--use-config",
        action="store_true",
        help="Use saved parameters from config file as defaults.",
    )
    add_arg(
        "-p",
        "--path",
        help="Custom download directory path. Uses configured default if not specified.",
    )
    add_arg(
        "-fp",
        "--ffmpeg-path",
        type=str,
        metavar="PATH",
        help="Path to ffmpeg binary or directory containing ffmpeg."
        "Passed to yt-dlp as ffmpeg_location. If omitted, yt-dlp searches PATH.",
    )
    add_arg(
        "-C",
        "--config-file",
        type=str,
        metavar="PATH",
        help="Path to a custom TOML config file. Overrides the platform-specific default.",
    )
    add_arg(
        "-v",
        "--only-video",
        action="store_true",
        help="Download a video file without audio track (video-only). Useful for editing, re-encoding, or when audio is not needed.",
    )
    add_arg(
        "-P",
        "--playlist",
        action="store_true",
        help="Expand playlist URLs into individual videos before downloading.\nDisable for faster startup when URLs are single videos.",
    )
    add_arg(
        "--cookies",
        metavar="BROWSER or PATH",
        help="Path to cookies file (e.g., 'cookies.txt') for authenticated downloads, or browser name ('brave', 'chrome', 'chromium', 'edge', 'opera', 'vivaldi', 'whale', 'firefox', 'safari') to extract cookies from browser.",
    )
    add_arg(
        "-r",
        "--remote",
        choices=("github", "npm"),
        help="Download external JavaScript components for bypassing anti-bot protections (e.g., JS challenges).\n'github' - download from yt-dlp GitHub repository,\n'npm' - download from NPM package registry.",
    )

    add_arg(
        "-S",
        "--subtitles",
        action="store_true",
        help="Download subtitles for the video. Use --subtitle-langs to specify languages.",
    )
    add_arg(
        "-Sl",
        "--subtitle-langs",
        type=str,
        metavar="LANGS",
        help="Comma-separated subtitle language codes, e.g. 'en,ru,ja'.",
    )
    add_arg(
        "-eS",
        "--embed-subs",
        action="store_true",
        help="Embed subtitles into the video container (requires FFmpeg).",
    )
    add_arg(
        "-aS",
        "--auto-subs",
        action="store_true",
        help="Include auto-generated subtitles (in addition to manually uploaded ones).",
    )

    add_arg(
        "-y",
        "--ytdlp-args",
        type=str,
        metavar="dict as a str",
        help=(
            "Extra yt-dlp options as a dict object. "
            "Merged last; 'postprocessors' are extended, other keys override."
        ),
    )
