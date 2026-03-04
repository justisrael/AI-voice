"""Deepgram-specific types and models."""

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class WordInfo(BaseModel):
    """Individual word information from Deepgram."""
    word: str
    start: float
    end: float
    confidence: float
    punctuated_word: Optional[str] = None
    
    @property
    def duration(self) -> float:
        return self.end - self.start


class Utterance(BaseModel):
    """Utterance (speech segment) from Deepgram."""
    id: str
    transcript: str
    confidence: float
    start: float
    end: float
    words: List[WordInfo]
    speaker: Optional[int] = None
    
    @property
    def duration(self) -> float:
        return self.end - self.start
    
    @property
    def word_count(self) -> int:
        return len(self.words)


class TranscriptMetadata(BaseModel):
    """Metadata about the transcription."""
    request_id: str
    duration: float
    channels: int
    created: datetime = Field(default_factory=datetime.utcnow)


class FillerWord(BaseModel):
    """Detected filler word."""
    word: str
    start: float
    end: float
    confidence: float


class DeepgramTranscript(BaseModel):
    """Complete Deepgram transcription result."""
    
    # Full transcript
    transcript: str
    confidence: float
    
    # Words
    words: List[WordInfo]
    
    # Utterances (if requested)
    utterances: Optional[List[Utterance]] = None
    
    # Filler words (if detected)
    filler_words: Optional[List[FillerWord]] = None
    
    # Metadata
    metadata: TranscriptMetadata
    
    # Raw response (for debugging)
    raw_response: Optional[dict] = None
    
    @property
    def duration(self) -> float:
        """Total audio duration in seconds."""
        return self.metadata.duration
    
    @property
    def word_count(self) -> int:
        """Total number of words."""
        return len(self.words)
    
    @property
    def filler_word_count(self) -> int:
        """Number of filler words detected."""
        return len(self.filler_words) if self.filler_words else 0
