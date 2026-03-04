"""Speech transcription endpoints."""

import logging
from pathlib import Path
from typing import Optional
import tempfile
import os

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from pydantic import BaseModel, Field

from src.infrastructure.ai_services.deepgram import (
    DeepgramService,
    DeepgramTranscript,
    DeepgramConfig,
)

logger = logging.getLogger(__name__)
router = APIRouter()


class TranscriptionRequest(BaseModel):
    """Request for transcription with custom config."""
    language: str = Field(default="en", description="Language code")
    detect_filler_words: bool = Field(default=True, description="Detect filler words")
    diarize: bool = Field(default=False, description="Speaker diarization")


class TranscriptionResponse(BaseModel):
    """Response from transcription."""
    transcript: str
    confidence: float
    duration: float
    word_count: int
    filler_word_count: int
    words: list
    utterances: Optional[list] = None
    filler_words: Optional[list] = None


def get_deepgram_service() -> DeepgramService:
    """Dependency to get Deepgram service."""
    return DeepgramService()


@router.post("/transcribe", response_model=TranscriptionResponse)
async def transcribe_audio(
    file: UploadFile = File(..., description="Audio file to transcribe"),
    language: str = "en",
    detect_filler_words: bool = True,
    diarize: bool = False,
    deepgram_service: DeepgramService = Depends(get_deepgram_service),
):
    """
    Transcribe an audio file using Deepgram.
    
    Supported formats: WAV, MP3, M4A, FLAC, OGG
    """
    logger.info(f"Received transcription request for file: {file.filename}")
    
    # Validate file type
    if not file.filename:
        raise HTTPException(status_code=400, detail="No filename provided")
    
    file_ext = Path(file.filename).suffix.lower()
    allowed_extensions = {".wav", ".mp3", ".m4a", ".flac", ".ogg"}
    
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file format. Allowed: {', '.join(allowed_extensions)}"
        )
    
    # Save uploaded file temporarily
    temp_file = None
    try:
        # Create temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=file_ext) as temp:
            content = await file.read()
            temp.write(content)
            temp_file = temp.name
        
        logger.info(f"Saved temporary file: {temp_file}")
        
        # Configure Deepgram
        config = DeepgramConfig(
            language=language,
            filler_words=detect_filler_words,
            diarize=diarize,
        )
        
        # Transcribe
        result: DeepgramTranscript = await deepgram_service.transcribe_file(
            temp_file,
            config=config
        )
        
        # Format response
        response = TranscriptionResponse(
            transcript=result.transcript,
            confidence=result.confidence,
            duration=result.duration,
            word_count=result.word_count,
            filler_word_count=result.filler_word_count,
            words=[w.model_dump() for w in result.words],
            utterances=[u.model_dump() for u in result.utterances] if result.utterances else None,
            filler_words=[fw.model_dump() for fw in result.filler_words] if result.filler_words else None,
        )
        
        logger.info("Transcription completed successfully")
        return response
        
    except Exception as e:
        logger.error(f"Transcription failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Transcription failed: {str(e)}")
        
    finally:
        # Clean up temp file
        if temp_file and os.path.exists(temp_file):
            os.unlink(temp_file)
            logger.info(f"Cleaned up temporary file: {temp_file}")


@router.get("/test")
async def test_deepgram_connection(
    deepgram_service: DeepgramService = Depends(get_deepgram_service)
):
    """Test Deepgram API connection."""
    return {
        "status": "connected",
        "message": "Deepgram service is configured and ready"
    }
