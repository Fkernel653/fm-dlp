import os

from fm_dlp.core.commands.download.options.codecs import (
    AUDIO_CODECS,
    VIDEO_CONTAINERS,
)


def add_download_args(parser) -> None:
    cpu = os.cpu_count() or 1
    default_j = min(5, cpu)

    parser.add_arg(
        "url",
        help="Single URL or comma/space-separated list of URLs. Can also be a path "
        "to a text file containing URLs (one per line).",
    )
    parser.add_arg("-ac", "--codec", type=str, choices=AUDIO_CODECS, help="Audio codec")
    parser.add_arg(
        "-cc", "--container", type=str, choices=VIDEO_CONTAINERS, help="Video container"
    )
    parser.add_arg("-vc", "--video-codec", type=str, help="Video codec")
    parser.add_arg(
        "-K",
        "--kbps",
        type=int,
        choices=(64, 128, 192, 256, 320),
        help="Audio bitrate in kbps",
    )
    parser.add_arg(
        "-Q",
        "--quality",
        type=str,
        metavar="QUALITY",
        help="Video quality preset: best, worst, 2160p, 1440p, 1080p, 720p, 480p, 360p, "
        "240p, 144p, or custom height (e.g., 720)",
    )
    parser.add_arg(
        "-j",
        "--jobs",
        type=int,
        choices=range(1, cpu + 1),
        default=default_j,
        metavar=f"1-{cpu}" if cpu > 1 else "1",
        help=f"Maximum number of concurrent downloads. Default: {default_j}",
    )
    parser.add_arg(
        "-q",
        "--quiet",
        action=True,
        default=False,
        help="Suppress yt-dlp output messages. Errors will still be shown",
    )
    parser.add_arg(
        "--no-warnings",
        action=False,
        dest="warnings",
        default=True,
        help="Suppress yt-dlp warnings. Errors will still be shown",
    )
    parser.add_arg(
        "--no-metadata",
        action=False,
        dest="metadata",
        default=True,
        help="Disable embedding metadata (title, artist, album) and thumbnail into audio files",
    )
    parser.add_arg(
        "-F",
        "--list-formats",
        action=True,
        default=False,
        help="View available audio/video formats (without download)",
    )
    parser.add_arg(
        "-k",
        "--keep",
        action=True,
        default=False,
        help="Keep the original downloaded file after conversion/post-processing",
    )
    parser.add_arg(
        "-s",
        "--save",
        action=True,
        default=False,
        help="Saving settings (except URL)",
    )
    parser.add_arg(
        "-u",
        "--use-config",
        action=True,
        default=False,
        help="Use saved parameters from config file as defaults",
    )
    parser.add_arg(
        "-p",
        "--path",
        type=str,
        metavar="PATH",
        help="Custom download directory path. Uses configured default if not specified",
    )
    parser.add_arg(
        "-fp",
        "--ffmpeg-path",
        type=str,
        metavar="PATH",
        help="Path to ffmpeg binary or directory containing ffmpeg. Passed to yt-dlp as "
        "ffmpeg_location. If omitted, yt-dlp searches PATH",
    )
    parser.add_arg(
        "-C",
        "--config-file",
        type=str,
        metavar="PATH",
        help="Path to a custom JSON config file. Overrides the platform-specific default",
    )
    parser.add_arg(
        "-v",
        "--only-video",
        action=True,
        default=False,
        help="Download a video file without audio track (video-only)",
    )
    parser.add_arg(
        "-P",
        "--playlist",
        action=True,
        default=False,
        help="Expand playlist URLs into individual videos before downloading",
    )
    parser.add_arg(
        "--cookies",
        type=str,
        metavar="BROWSER or PATH",
        help="Path to cookies file (e.g., 'cookies.txt') for authenticated downloads, "
        "or browser name ('brave', 'chrome', 'chromium', 'edge', 'opera', 'vivaldi', "
        "'whale', 'firefox', 'safari') to extract cookies from browser",
    )
    parser.add_arg(
        "-r",
        "--remote",
        type=str,
        choices=("github", "npm"),
        help="Download external JavaScript components for bypassing anti-bot protections. "
        "'github' - download from yt-dlp GitHub repository, 'npm' - download from NPM package registry",
    )
    parser.add_arg(
        "-S",
        "--subtitles",
        action=True,
        default=False,
        help="Download subtitles for the video. Use -Sl/--subtitle-langs to specify languages",
    )
    parser.add_arg(
        "-Sl",
        "--subtitle-langs",
        type=str,
        metavar="LANGS",
        help="Comma-separated subtitle language codes, e.g. 'en,ru,ja'",
    )
    parser.add_arg(
        "-aS",
        "--auto-subs",
        action=True,
        default=False,
        help="Include auto-generated subtitles (in addition to manually uploaded ones)",
    )
    parser.add_arg(
        "-y",
        "--ytdlp-args",
        type=str,
        metavar="dict as a str",
        help="Extra yt-dlp options as a dict object. Merged last; 'postprocessors' are "
        "extended, other keys override",
    )
