"""Supported codecs and containers for media download/conversion.

This module defines the allowed audio codecs, video containers, and the
default audio codec mapping for each video container.
"""

#: Tuple of supported audio codecs.
AUDIO_CODECS = ("mp3", "aac", "flac", "m4a", "opus", "vorbis", "wav", "alac")
"""Tuple of supported audio codecs."""

#: Tuple of supported video containers (wrapper formats).
VIDEO_CONTAINERS = ("mp4", "mov", "mkv", "webm", "avi", "flv")
"""Tuple of supported video containers."""

#: Combined tuple of all supported codecs and containers.
ALL_CODECS = AUDIO_CODECS + VIDEO_CONTAINERS
"""Concatenation of :data:`AUDIO_CODECS` and :data:`VIDEO_CONTAINERS`."""

#: Mapping of "video container -> default audio codec".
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
