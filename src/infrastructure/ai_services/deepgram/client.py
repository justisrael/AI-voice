"""Deepgram API client."""

import logging
from pathlib import Path
from typing import Optional, BinaryIO

from deepgram import DeepgramClient, PrerecordedOptions, FileSource
from deepgram.clients.prerecorded.v1 import PrerecordedResponse

from src.shared import settings, TranscriptionError
from .config import DeepgramConfig, default_config
from .types import (
    DeepgramTranscript,
    WordInfo,
    Utterance,
    FillerWord,
    TranscriptMetadata,
)

logger = logging.getLogger(__name__)


class DeepgramService:
    """Service for transcribing audio using Deepgram."""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Deepgram service.
        
        Args:
            api_key: Deepgram API key (defaults to settings)
        """
        self.api_key = api_key or settings.deepgram_api_key
        if not self.api_key:
            raise TranscriptionError("Deepgram API key not configured")
        
        self.client = DeepgramClient(self.api_key)
        logger.info("Deepgram service initialized")
    
    async def transcribe_file(
        self,
        file_path: str | Path,
        config: Optional[DeepgramConfig] = None
    ) -> DeepgramTranscript:
        """
        Transcribe an audio file.
        
        Args:
            file_path: Path to audio file
            config: Transcription configuration
            
        Returns:
            DeepgramTranscript with full results
        """
        config = config or default_config
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise TranscriptionError(f"Audio file not found: {file_path}")
        
        logger.info(f"Transcribing file: {file_path}")
        
        try:
            # Read file
            with open(file_path, "rb") as audio_file:
                buffer_data = audio_file.read()
            
            payload: FileSource = {
                "buffer": buffer_data,
            }
            
            # Create options
            options = PrerecordedOptions(**config.to_deepgram_options())
            
            # Call Deepgram API
            response: PrerecordedResponse = self.client.listen.prerecorded.v("1").transcribe_file(
                payload, options
            )
            
            # Parse response
            transcript = self._parse_response(response)
            
            logger.info(
                f"Transcription completed: {transcript.word_count} words, "
                f"{transcript.duration:.2f}s duration"
            )
            
            return transcript
            
        except Exception as e:
            logger.error(f"Transcription failed: {str(e)}")
            raise TranscriptionError(f"Failed to transcribe audio: {str(e)}")
    
    async def transcribe_buffer(
        self,
        audio_buffer: bytes,
        config: Optional[DeepgramConfig] = None
    ) -> DeepgramTranscript:
        """
        Transcribe audio from bytes buffer.
        
        Args:
            audio_buffer: Audio data as bytes
            config: Transcription configuration
            
        Returns:
            DeepgramTranscript with full results
        """
        config = config or default_config
        
        logger.info(f"Transcribing audio buffer ({len(audio_buffer)} bytes)")
        
        try:
            payload: FileSource = {
                "buffer": audio_buffer,
            }
            
            options = PrerecordedOptions(**config.to_deepgram_options())
            
            response: PrerecordedResponse = self.client.listen.rest.v("1").transcribe_file(
                payload, options
            )
            
            transcript = self._parse_response(response)
            
            logger.info(
                f"Transcription completed: {transcript.word_count} words, "
                f"{transcript.duration:.2f}s duration"
            )
            
            return transcript
            
        except Exception as e:
            logger.error(f"Transcription failed: {str(e)}")
            raise TranscriptionError(f"Failed to transcribe audio: {str(e)}")
    
    def _parse_response(self, response: PrerecordedResponse) -> DeepgramTranscript:
        """
        Parse Deepgram API response into our domain model.
        
        Args:
            response: Raw Deepgram response
            
        Returns:
            Parsed DeepgramTranscript
        """
        try:
            result = response.results.channels[0].alternatives[0]
            
            # Parse words
            words = [
                WordInfo(
                    word=w.word,
                    start=w.start,
                    end=w.end,
                    confidence=w.confidence,
                    punctuated_word=w.punctuated_word if hasattr(w, 'punctuated_word') else None,
                )
                for w in result.words
            ]
            
            # Parse utterances (if available)
            utterances = None
            if hasattr(response.results, 'utterances') and response.results.utterances:
                utterances = [
                    Utterance(
                        id=u.id,
                        transcript=u.transcript,
                        confidence=u.confidence,
                        start=u.start,
                        end=u.end,
                        words=[
                            WordInfo(
                                word=w.word,
                                start=w.start,
                                end=w.end,
                                confidence=w.confidence,
                                punctuated_word=w.punctuated_word if hasattr(w, 'punctuated_word') else None,
                            )
                            for w in u.words
                        ],
                        speaker=u.speaker if hasattr(u, 'speaker') else None,
                    )
                    for u in response.results.utterances
                ]
            
            # Parse filler words (if available)
            filler_words = None
            if hasattr(result, 'filler_words') and result.filler_words:
                filler_words = [
                    FillerWord(
                        word=fw.word,
                        start=fw.start,
                        end=fw.end,
                        confidence=fw.confidence,
                    )
                    for fw in result.filler_words
                ]
            
            # Metadata
            metadata = TranscriptMetadata(
                request_id=response.metadata.request_id,
                duration=response.metadata.duration,
                channels=response.metadata.channels,
            )
            
            return DeepgramTranscript(
                transcript=result.transcript,
                confidence=result.confidence,
                words=words,
                utterances=utterances,
                filler_words=filler_words,
                metadata=metadata,
                raw_response=response.to_dict() if hasattr(response, 'to_dict') else None,
            )
            
        except Exception as e:
            logger.error(f"Failed to parse Deepgram response: {str(e)}")
            raise TranscriptionError(f"Failed to parse transcription response: {str(e)}")
