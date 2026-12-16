def validate_ffmpeg(ffmpeg_path: str | None, echo_error) -> None:
    """Verify FFmpeg is installed."""
    if ffmpeg_path:
        return

    import shutil

    if shutil.which("ffmpeg") is not None:
        return
    echo_error(
        "FFmpeg is not installed or not found in system PATH!\nInstall FFmpeg and ensure it's accessible from the command line or specify the path manually via ffmpeg_path."
    )
