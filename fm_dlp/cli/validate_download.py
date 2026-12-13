def validate_ffmpeg(ffmpeg_path: str | None, color: bool) -> None:
    """Verify FFmpeg is installed."""
    if ffmpeg_path:
        return

    import shutil

    if shutil.which("ffmpeg") is not None:
        return

    from fm_dlp.core.io import echo_error, set_colors

    set_colors(color)
    echo_error(
        "FFmpeg is not installed or not found in system PATH!\nInstall FFmpeg and ensure it's accessible from the command line or specify the path manually via ffmpeg_path."
    )
