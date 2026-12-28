"""
fm-dlp — Python CLI wrapper over yt-dlp.

Main entry point for the fm-dlp CLI application. Provides three commands:
- config: Configure the default download directory path
- search: Search for music tracks, albums, or videos on YouTube/YTMusic
- download: Download audio or video content from various supported platforms

Supports 1000+ platforms via yt-dlp, multiple audio/video codecs, concurrent
downloads, metadata embedding, and cookie-based authentication.

Requires Python 3.11+ and ffmpeg for conversion.

Usage Examples:
    fm-dlp config ~/Music
    fm-dlp search "query"
    fm-dlp download "URL"

For more information, visit: https://codeberg.org/Fkernel653/fm-dlp
"""

__version__ = "4.9.9.5.2"


def main():
    """Main entry point for fm-dlp CLI."""
    try:
        from .cli.build import BuildCLI

        cli = BuildCLI()

        root = cli.root
        parsed = root.parse()

        command = parsed.get("command")
        if command is None:
            root._print_help()

        cli.run(command, parsed)

    except KeyboardInterrupt:
        return
    except ValueError as e:
        from .core.io import error

        error(str(e))
