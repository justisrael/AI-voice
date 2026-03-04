"""Deepgram service module."""

from .client import DeepgramService
from .config import DeepgramConfig, default_config
from .types import (
    DeepgramTranscript,
    WordInfo,
    Utterance,
    FillerWord,
    TranscriptMetadata,
)

__all__ = [
    "DeepgramService",
    "DeepgramConfig",
    "default_config",
    "DeepgramTranscript",
    "WordInfo",
    "Utterance",
    "FillerWord",
    "TranscriptMetadata",
]
