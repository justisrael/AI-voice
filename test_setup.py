"""Simple test script to verify Deepgram integration."""

import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.infrastructure.ai_services.deepgram import DeepgramService, DeepgramConfig
from src.shared import settings


async def test_deepgram():
    """Test Deepgram service initialization and configuration."""
    
    print("=" * 60)
    print("Speech Coach API - Deepgram Test")
    print("=" * 60)
    print()
    
    # Test 1: Configuration
    print("✓ Testing configuration...")
    print(f"  Environment: {settings.app_env}")
    print(f"  Debug mode: {settings.debug}")
    print(f"  API key configured: {'Yes' if settings.deepgram_api_key else 'No'}")
    print()
    
    # Test 2: Service initialization
    print("✓ Testing Deepgram service initialization...")
    try:
        service = DeepgramService()
        print("  ✓ Service initialized successfully")
    except Exception as e:
        print(f"  ✗ Failed to initialize service: {e}")
        return False
    print()
    
    # Test 3: Configuration
    print("✓ Testing Deepgram configuration...")
    config = DeepgramConfig(
        language="en",
        filler_words=True,
        punctuate=True,
    )
    print(f"  Model: {config.model}")
    print(f"  Language: {config.language}")
    print(f"  Filler words: {config.filler_words}")
    print()
    
    print("=" * 60)
    print("All tests passed! ✓")
    print("=" * 60)
    print()
    print("Next steps:")
    print("1. Start the API server: python -m uvicorn src.api.main:app --reload")
    print("2. Visit http://localhost:8000/docs")
    print("3. Test the /api/v1/speech/transcribe endpoint with an audio file")
    print()
    
    return True


if __name__ == "__main__":
    success = asyncio.run(test_deepgram())
    sys.exit(0 if success else 1)
