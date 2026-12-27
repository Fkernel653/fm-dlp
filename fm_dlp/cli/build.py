class BuildCLI:
    @classmethod
    def _build_cli(cls):
        """Build the root CLI and register subcommands."""
        from .cli import CLI
        from .parsers import add_config_args, add_download_args, add_search_args

        root = CLI(
            prog="fm-dlp",
            description="CLI tool for searching YouTube/YTMusic and downloading audio/video from 1000+ sites",
        )

        search = root.add_subparser(
            "search", "Search for music tracks or videos on YouTube/YTMusic"
        )
        add_search_args(search)

        config = root.add_subparser("config", "Configure the application settings")
        add_config_args(config)

        download = root.add_subparser(
            "download", "Download audio or video content from supported platforms"
        )
        add_download_args(download)

        return root

    @classmethod
    def run(cls, command: str, a) -> None:
        """Dispatch parsed args to the appropriate command handler."""
        if command == "config":
            from fm_dlp.core.commands.config.path import PathManager
            from fm_dlp.core.io import set_colors

            set_colors(a["color"])
            PathManager(a["quiet"], a["warnings"], a["config_file"]).set_path(a["path"])

        elif command == "search":
            from fm_dlp.core.commands.search.executor import Search
            from fm_dlp.core.io import echo, set_colors

            set_colors(a["color"])
            for result in Search(
                a["query"],
                a["limit"],
                a["yt_video"],
                a["album"],
                a["raw"],
                a["only_url"],
                a["color"],
            ).search():
                echo(result)

        elif command == "download":
            import shutil

            from fm_dlp.core.io import error, set_colors

            set_colors(a["color"])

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
                        a["kbps"],
                        a["quality"],
                        a["jobs"],
                        a["quiet"],
                        a["warnings"],
                        a["metadata"],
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
                        a["embed_subs"],
                        a["auto_subs"],
                        a["color"],
                        a["ytdlp_args"],
                    )
                )
            )
