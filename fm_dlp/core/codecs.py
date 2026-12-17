"""Supported codecs and containers for media download/conversion.

This module defines the allowed audio codecs, video containers, and the
default audio codec mapping for each video container.
"""

AUDIO_CODECS = ("mp3", "aac", "flac", "m4a", "opus", "vorbis", "wav", "alac")
"""Tuple of supported audio codecs."""

VIDEO_CONTAINERS = ("mp4", "mov", "mkv", "webm", "avi", "flv")
"""Tuple of supported video containers."""

VIDEO_CONTAINER_AUDIO_MAP = {
    "mp4": "m4a",
    "mov": "m4a",
    "mkv": "opus",
    "webm": "opus",
    "avi": "mp3",
    "flv": "aac",
}
"""Default audio codec to use for each video container.

Keys are elements of :data:`VIDEO_CONTAINERS`; values are elements of
:data:`AUDIO_CODECS`.
"""
