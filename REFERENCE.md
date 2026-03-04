# 📋 One-Page Reference Card

## 🚀 Quick Start (30 seconds)
```bash
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add DEEPGRAM_API_KEY to .env
./run.sh
```

## 🔑 Essential Commands
```bash
# Start server
./run.sh
python -m uvicorn src.api.main:app --reload

# Test setup
python test_setup.py

# Format code
black src/

# Install package
pip install package-name && pip freeze > requirements.txt
```

## 🌐 Key URLs
- Swagger: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Health: http://localhost:8000/api/v1/health

## 📡 API Endpoints

### Health Check
```bash
GET /api/v1/health
```

### Transcribe Audio
```bash
POST /api/v1/speech/transcribe
Content-Type: multipart/form-data

Parameters:
- file: Audio file (required)
- language: en (optional)
- detect_filler_words: true (optional)
- diarize: false (optional)
```

### curl Example
```bash
curl -X POST "http://localhost:8000/api/v1/speech/transcribe" \
  -F "file=@audio.mp3" \
  -F "language=en" \
  -F "detect_filler_words=true"
```

## 📁 Project Layout
```
speech-coach-api/
├── src/
│   ├── shared/           # Config, exceptions, types
│   ├── infrastructure/   # Deepgram service
│   └── api/             # FastAPI endpoints
├── requirements.txt
├── .env
└── run.sh
```

## 🔧 Environment Variables (.env)
```env
DEEPGRAM_API_KEY=your-key-here
APP_ENV=development
DEBUG=true
PORT=8000
LOG_LEVEL=INFO
```

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| ModuleNotFoundError | Activate venv: `source venv/bin/activate` |
| Port in use | Change: `--port 8001` |
| API key error | Check `.env`, restart server |
| Import error | `pip install -r requirements.txt` |

## 📚 Documentation Files
- `README.md` - Full documentation
- `QUICKSTART.md` - Fast setup
- `SETUP.md` - Step-by-step guide
- `STRUCTURE.md` - Architecture
- `PROJECT_SUMMARY.md` - Overview

## 🎯 Response Format
```json
{
  "transcript": "Full text...",
  "confidence": 0.95,
  "duration": 10.5,
  "word_count": 25,
  "filler_word_count": 2,
  "words": [{
    "word": "hello",
    "start": 0.0,
    "end": 0.5,
    "confidence": 0.98
  }],
  "filler_words": [{
    "word": "um",
    "start": 2.5,
    "end": 2.7
  }]
}
```

## 🔌 Adding New Endpoints

1. Create file: `src/api/v1/your_feature.py`
2. Define router: `router = APIRouter()`
3. Add endpoint: `@router.post("/endpoint")`
4. Include in `src/api/v1/router.py`:
   ```python
   from .your_feature import router as feature_router
   router.include_router(feature_router, prefix="/feature")
   ```

## 🏗️ Next Steps Checklist
- [ ] Add S3 storage service
- [ ] Create domain models (speech analysis)
- [ ] Add PostgreSQL database
- [ ] Implement coaching agent
- [ ] Set up Celery workers
- [ ] Add authentication
- [ ] Create frontend

## 💾 Deepgram Configuration
```python
from src.infrastructure.ai_services.deepgram import DeepgramConfig

config = DeepgramConfig(
    model="nova-2",        # or "base"
    language="en",         # or "es", "fr", etc.
    punctuate=True,
    filler_words=True,
    diarize=False,         # Speaker separation
    utterances=True,       # Segment into utterances
    smart_format=True
)
```

## 🧪 Testing
```bash
# Test config
python test_setup.py

# Test API manually
curl http://localhost:8000/api/v1/health

# Test transcription
curl -X POST http://localhost:8000/api/v1/speech/transcribe \
  -F "file=@test.mp3"
```

## 📞 Support Resources
- Deepgram Docs: https://developers.deepgram.com/
- FastAPI Docs: https://fastapi.tiangolo.com/
- Pydantic Docs: https://docs.pydantic.dev/

---
**Keep this card handy while developing!** 📌
