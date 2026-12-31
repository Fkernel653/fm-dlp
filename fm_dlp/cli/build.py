from ..core.io import echo, error, set_colors
from .cli import CLI
from .parsers import add_config_args, add_download_args, add_search_args


class BuildCLI:
    def __init__(self):
        """Build the root CLI and register subcommands."""
        self.root = CLI(
            prog="fm-dlp",
            description="CLI tool for searching YouTube/YTMusic and downloading audio/video from 1000+ sites",
        )

        search = self.root.add_subparser(
            "search", "Search for music tracks or videos on YouTube/YTMusic"
        )
        add_search_args(search)

        config = self.root.add_subparser("config", "Configure the application settings")
        add_config_args(config)

        download = self.root.add_subparser(
            "download", "Download audio/video content from supported platforms"
        )
        add_download_args(download)

        self.args = self.root.parse()

        set_colors(not self.args.get("no_color", False))

    def run(self, command: str) -> None:
        """Dispatch parsed args to the appropriate command handler."""

        a = self.args
        color = not a["no_color"]

        if command == "config":
            from fm_dlp.core.commands.config.path import PathManager

            PathManager(a["quiet"], a["warnings"], a["config_file"]).set_path(a["path"])

        elif command == "search":
            from fm_dlp.core.commands.search.executor import Search

            for result in Search(
                a["query"],
                a["limit"],
                a["yt_video"],
                a["album"],
                a["raw"],
                a["only_url"],
                color,
            ).search():
                echo(result)

        elif command == "download":
            import shutil

            if not (a["ffmpeg_path"] or shutil.which("ffmpeg")):
                error(
                    "FFmpeg not found in system PATH!\n"
                    "Install FFmpeg or specify its path via -fp/--ffmpeg-path."
                )

            import asyncio

            from fm_dlp.core.commands.download.executor.async_download import (
                run_downloader,
            )
            from fm_dlp.core.commands.download.params import DownloadParams

            asyncio.run(
                run_downloader(
                    DownloadParams(
                        a["url"],
                        a["codec"],
                        a["container"],
                        a["video_codec"],
                        a["kbps"],
                        a["quality"],
                        a["jobs"],
                        a["quiet"],
                        a["warnings"],
                        a["metadata"],
                        a["list_formats"],
                        a["keep"],
                        a["save"],
                        a["use_config"],
                        a["path"],
                        a["ffmpeg_path"],
                        a["config_file"],
                        a["only_video"],
                        a["playlist"],
                        a["cookies"],
                        a["remote"],
                        a["subtitles"],
                        a["subtitle_langs"],
                        a["auto_subs"],
                        color,
                        a["ytdlp_args"],
                    )
                )
            )
