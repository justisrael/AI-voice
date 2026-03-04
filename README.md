# Speech Coach API

AI-powered speech coaching platform backend - Deepgram transcription service.

## Architecture

DDD-style modular architecture:

```
src/
├── shared/              # Shared kernel (config, exceptions, types)
├── infrastructure/      # External services
│   └── ai_services/
│       └── deepgram/    # Deepgram transcription service
├── domain/              # Business logic (coming soon)
├── application/         # Use cases (coming soon)
└── api/                 # HTTP endpoints
    └── v1/
        ├── health.py    # Health check
        └── speech.py    # Transcription endpoints
```

## Prerequisites

- Python 3.11+
- Deepgram API key ([Get one here](https://console.deepgram.com/))

## Setup

### 1. Clone and Navigate

```bash
cd speech-coach-api
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 4. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your Deepgram API key:

```env
DEEPGRAM_API_KEY=your-actual-deepgram-api-key-here
```

## Running the API

### Development Mode

```bash
# From the root directory
python -m uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

Or:

```bash
cd src/api
python main.py
```

### Production Mode

```bash
uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Endpoints

Once running, visit: **http://localhost:8000**

### Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Available Endpoints

#### Health Check
```bash
GET http://localhost:8000/api/v1/health
```

#### Test Deepgram Connection
```bash
GET http://localhost:8000/api/v1/speech/test
```

#### Transcribe Audio
```bash
POST http://localhost:8000/api/v1/speech/transcribe
```

**Parameters:**
- `file` (required): Audio file (WAV, MP3, M4A, FLAC, OGG)
- `language` (optional): Language code (default: "en")
- `detect_filler_words` (optional): Detect filler words (default: true)
- `diarize` (optional): Speaker diarization (default: false)

**Example with curl:**

```bash
curl -X POST "http://localhost:8000/api/v1/speech/transcribe?language=en&detect_filler_words=true" \
  -F "file=@/path/to/your/audio.mp3"
```

**Example Response:**

```json
{
  "transcript": "Hello, this is a test transcription.",
  "confidence": 0.95,
  "duration": 3.5,
  "word_count": 6,
  "filler_word_count": 0,
  "words": [
    {
      "word": "hello",
      "start": 0.0,
      "end": 0.5,
      "confidence": 0.98,
      "punctuated_word": "Hello"
    }
  ],
  "utterances": [...],
  "filler_words": []
}
```

## Testing with Sample Audio

You can test with any audio file or use online resources:

```bash
# Download a sample
curl -O https://www2.cs.uic.edu/~i101/SoundFiles/gettysburg10.wav

# Transcribe it
curl -X POST "http://localhost:8000/api/v1/speech/transcribe" \
  -F "file=@gettysburg10.wav"
```

## Project Structure Details

### `src/shared/`
- `config.py` - Environment configuration with Pydantic
- `exceptions.py` - Custom application exceptions
- `types.py` - Shared enums and type aliases

### `src/infrastructure/ai_services/deepgram/`
- `client.py` - Deepgram API client
- `config.py` - Deepgram configuration options
- `types.py` - Deepgram response models

### `src/api/v1/`
- `health.py` - Health check endpoint
- `speech.py` - Speech transcription endpoints
- `router.py` - Main v1 router

## Development

### Code Formatting

```bash
black src/
```

### Linting

```bash
ruff check src/
```

### Type Checking

```bash
mypy src/
```

## Next Steps

1. **Add Storage Service** - S3 integration for audio files
2. **Add Domain Layer** - Speech analysis business logic
3. **Add Application Layer** - Use cases and orchestration
4. **Add Queue Workers** - Async processing with Celery/RQ
5. **Add Database** - PostgreSQL with SQLAlchemy
6. **Add Analytics** - Speech metrics calculation

## Environment Variables Reference

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `DEEPGRAM_API_KEY` | Yes | - | Deepgram API key |
| `APP_ENV` | No | development | Environment (development/staging/production) |
| `DEBUG` | No | true | Debug mode |
| `HOST` | No | 0.0.0.0 | Server host |
| `PORT` | No | 8000 | Server port |
| `LOG_LEVEL` | No | INFO | Logging level |

## Troubleshooting

### "Deepgram API key not configured"
- Make sure `.env` file exists
- Verify `DEEPGRAM_API_KEY` is set correctly
- Restart the server after changing `.env`

### "Module not found"
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt`
- Check you're running from the correct directory

### Audio file upload fails
- Check file format is supported (WAV, MP3, M4A, FLAC, OGG)
- Verify file size is reasonable (< 100MB recommended)
- Check server logs for detailed error messages

## License

MIT
