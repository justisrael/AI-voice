"""Deepgram-specific configuration."""

from pydantic import BaseModel, Field
from typing import Optional


class DeepgramConfig(BaseModel):
    """Deepgram transcription configuration."""
    
    # Model
    model: str = Field(default="nova-2", description="Deepgram model to use")
    
    # Language
    language: str = Field(default="en", description="Language code")
    
    # Features
    punctuate: bool = Field(default=True, description="Add punctuation")
    diarize: bool = Field(default=False, description="Speaker diarization")
    smart_format: bool = Field(default=True, description="Smart formatting")
    
    # Utterances (for filler word detection)
    utterances: bool = Field(default=True, description="Split into utterances")
    utt_split: float = Field(default=0.8, description="Utterance split threshold (seconds)")
    
    # Filler words
    filler_words: bool = Field(default=True, description="Detect filler words")
    
    # Alternatives
    alternatives: int = Field(default=1, description="Number of transcription alternatives")
    
    # Timing
    paragraphs: bool = Field(default=True, description="Detect paragraphs")
    
    def to_deepgram_options(self) -> dict:
        """Convert to Deepgram SDK options format."""
        return {
            "model": self.model,
            "language": self.language,
            "punctuate": self.punctuate,
            "diarize": self.diarize,
            "smart_format": self.smart_format,
            "utterances": self.utterances,
            "utt_split": self.utt_split,
            "filler_words": self.filler_words,
            "alternatives": self.alternatives,
            "paragraphs": self.paragraphs,
        }


# Default configuration
default_config = DeepgramConfig()
