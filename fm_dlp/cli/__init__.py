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

        from .. import __version__
        from .parsers import (
            create_config_parser,
            create_download_parser,
            create_search_parser,
        )

        parser = argparse.ArgumentParser(
            prog="fm-dlp",
            description="CLI tool for searching YouTube/YTMusic and downloading audio/video from 1000+ sites",
        )
        parser.add_argument("-V", "--version", action="version", version=__version__)
        parser.add_argument(
            "--no-color",
            action="store_true",
            help="Disable colored output globally",
        )

        subparsers = parser.add_subparsers(dest="command", required=True)

        create_config_parser(subparsers)
        create_search_parser(subparsers)
        create_download_parser(subparsers)

        a = parser.parse_args()
        color = not a.no_color

        if a.command == "config":
            """Persist the download directory to the config file."""
            from fm_dlp.core.config.path import PathManager
            from fm_dlp.core.io import set_colors

            set_colors(color)

            PathManager(a.quiet, a.config_file).set_path(a.path)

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
            from fm_dlp.core.commands.download.executor.async_download import (
                run_downloader,
            )
            from fm_dlp.core.commands.download.params import DownloadParams
            from fm_dlp.core.config.path import PathManager
            from fm_dlp.core.io import error, set_colors

            set_colors(color)

            path = a.path or PathManager(a.quiet, a.config_file).get_path()

            import shutil

            if not (a.ffmpeg_path or shutil.which("ffmpeg")):
                error(
                    "FFmpeg not found in system PATH!\n"
                    "Install FFmpeg or specify its path via -fp/--ffmpeg-path."
                )

            import asyncio

            asyncio.run(
                run_downloader(
                    DownloadParams(
                        url=a.url,
                        codec=a.codec,
                        container=a.container,
                        kbps=a.kbps,
                        quality=a.quality,
                        jobs=a.jobs,
                        quiet=a.quiet,
                        warnings=a.warnings,
                        metadata=a.metadata,
                        keep=a.keep,
                        save=a.save,
                        use_config=a.use_config,
                        path=path,
                        ffmpeg_path=a.ffmpeg_path,
                        config_file=a.config_file,
                        only_video=a.only_video,
                        playlist=a.playlist,
                        cookies=a.cookies,
                        remote=a.remote,
                        subtitles=a.subtitles,
                        subtitle_langs=a.subtitle_langs,
                        embed_subs=a.embed_subs,
                        auto_subs=a.auto_subs,
                        color=color,
                        ytdlp_args=a.ytdlp_args,
                    )
                )
            )

    except KeyboardInterrupt:
        return
