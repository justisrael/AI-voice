# Quick Start Guide

## Initial Setup (5 minutes)

### 1. Install Dependencies
```bash
# Activate virtual environment
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
# Copy example
cp .env.example .env

# Edit with your API key
nano .env  # or use your preferred editor
```

Required in `.env`:
```
DEEPGRAM_API_KEY=your-key-here
```

### 3. Test Configuration
```bash
python test_setup.py
```

### 4. Start Server
```bash
# Option 1: Using the run script
chmod +x run.sh
./run.sh

# Option 2: Direct command
python -m uvicorn src.api.main:app --reload
```

## First API Call

### Using curl
```bash
# 1. Test health
curl http://localhost:8000/api/v1/health

# 2. Test Deepgram connection
curl http://localhost:8000/api/v1/speech/test

# 3. Transcribe audio
curl -X POST "http://localhost:8000/api/v1/speech/transcribe" \
  -F "file=@your-audio.mp3" \
  -F "language=en" \
  -F "detect_filler_words=true"
```

### Using Python
```python
import requests

# Upload and transcribe
with open("audio.mp3", "rb") as f:
    response = requests.post(
        "http://localhost:8000/api/v1/speech/transcribe",
        files={"file": f},
        params={
            "language": "en",
            "detect_filler_words": True
        }
    )

result = response.json()
print(result["transcript"])
```

### Using the Swagger UI
1. Go to http://localhost:8000/docs
2. Click on `/api/v1/speech/transcribe`
3. Click "Try it out"
4. Upload your audio file
5. Click "Execute"

## Common Commands

```bash
# Start development server
python -m uvicorn src.api.main:app --reload

# Start with specific port
python -m uvicorn src.api.main:app --reload --port 8080

# Format code
black src/

# Run linter
ruff check src/

# View logs with more detail
LOG_LEVEL=DEBUG python -m uvicorn src.api.main:app --reload
```

## Project Structure Quick Reference

```
src/
├── shared/                    # Configuration, exceptions, types
├── infrastructure/            
│   └── ai_services/
│       └── deepgram/         # Deepgram service
│           ├── client.py     # Main API client
│           ├── config.py     # Configuration
│           └── types.py      # Response models
└── api/
    └── v1/
        ├── health.py         # Health check
        └── speech.py         # Transcription endpoint
```

## Troubleshooting

**Server won't start:**
- Check venv is activated: `which python` should show path with `venv`
- Verify packages installed: `pip list`
- Check `.env` file exists

**API key error:**
- Verify `DEEPGRAM_API_KEY` in `.env`
- No spaces or quotes around the key
- Restart server after changing `.env`

**Import errors:**
- Run from project root directory
- Check all `__init__.py` files exist
- Reinstall: `pip install -r requirements.txt --force-reinstall`

## Next Features to Add

1. **Storage Service** - Save audio files to S3
2. **Speech Analysis** - Calculate metrics (WPM, pauses, etc.)
3. **User Profiles** - Store user data and history
4. **Coaching Agent** - Generate improvement suggestions
5. **Background Workers** - Async processing with Celery

## Getting Help

- Check logs in console output
- Visit http://localhost:8000/docs for API documentation
- Review README.md for detailed information
