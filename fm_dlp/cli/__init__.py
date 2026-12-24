def main():
    """
    Main entry point for fm-dlp CLI.

    Parses arguments and dispatches to one of three subcommands:
        - search:   query YouTube/YTMusic and stream results to stdout.
        - download: validate and run the async downloader for a given URL.
        - config:   persist the default download directory.

    Global flags:
        -V/--version : print version and exit.
        --no-color   : disable ANSI colors for the whole session.

    Heavy imports are lazy; Ctrl+C exits cleanly.
    """
    try:
        """Set up the root parser, global flags, and subparsers."""
        import argparse

        parser = argparse.ArgumentParser(
            prog="fm-dlp",
            description="CLI tool for searching YouTube/YTMusic and downloading audio/video from 1000+ sites",
        )
        from .. import __version__

        parser.add_argument("-V", "--version", action="version", version=__version__)
        parser.add_argument(
            "--no-color",
            action="store_true",
            help="Disable colored output globally",
        )

        subparsers = parser.add_subparsers(dest="command", required=True)

        from .parsers import (
            create_config_parser,
            create_download_parser,
            create_search_parser,
        )

        create_config_parser(subparsers)
        create_search_parser(subparsers)
        create_download_parser(subparsers)

        a = parser.parse_args()
        color = not a.no_color

        if a.command == "config":
            """Persist the download directory to the config file."""
            from fm_dlp.core.commands.config.path import PathManager
            from fm_dlp.core.io import set_colors

            set_colors(color)

            PathManager(a.quiet, a.warnings, a.config_file).set_path(a.path)

        elif a.command == "search":
            """Search YouTube/YTMusic and echo each formatted result."""
            from fm_dlp.core.commands.search.executor import Search
            from fm_dlp.core.io import echo, set_colors

            set_colors(color)

            for result in Search(
                a.query,
                a.limit,
                a.yt_video,
                a.album,
                a.raw,
                a.only_url,
                color,
            ).search():
                echo(result)

        elif a.command == "download":
            """Resolve path, then run the async downloader."""
            import shutil

            from fm_dlp.core.io import error, set_colors

            set_colors(color)

            if not (a.ffmpeg_path or shutil.which("ffmpeg")):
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
                        a.url,
                        a.codec,
                        a.container,
                        a.kbps,
                        a.quality,
                        a.jobs,
                        a.quiet,
                        a.warnings,
                        a.metadata,
                        a.keep,
                        a.save,
                        a.use_config,
                        a.path,
                        a.ffmpeg_path,
                        a.config_file,
                        a.only_video,
                        a.playlist,
                        a.cookies,
                        a.remote,
                        a.subtitles,
                        a.subtitle_langs,
                        a.embed_subs,
                        a.auto_subs,
                        color,
                        a.ytdlp_args,
                    )
                )
            )

    except KeyboardInterrupt:
        return
