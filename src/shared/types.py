"""Shared types and enums."""

from enum import Enum
from typing import TypeAlias


class AudioFormat(str, Enum):
    """Supported audio formats."""
    WAV = "wav"
    MP3 = "mp3"
    M4A = "m4a"
    FLAC = "flac"
    OGG = "ogg"


class ProcessingStatus(str, Enum):
    """Processing status for async operations."""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class Language(str, Enum):
    """Supported languages for transcription."""
    ENGLISH = "en"
    SPANISH = "es"
    FRENCH = "fr"
    GERMAN = "de"
    ITALIAN = "it"
    PORTUGUESE = "pt"
    # Add more as needed


# Type aliases
AudioFileID: TypeAlias = str
SessionID: TypeAlias = str
UserID: TypeAlias = str
