# Speech Coach API - Project Structure

```
speech-coach-api/
│
├── 📄 README.md                          # Main documentation
├── 📄 QUICKSTART.md                      # Quick start guide
├── 📄 requirements.txt                   # Python dependencies
├── 📄 requirements-dev.txt               # Dev dependencies
├── 📄 .env.example                       # Environment template
├── 📄 .gitignore                         # Git ignore rules
├── 📄 test_setup.py                      # Setup verification script
├── 📄 run.sh                             # Quick start script
│
├── 🐍 venv/                              # Virtual environment (create this)
│
└── 📁 src/                               # Source code
    ├── 📄 __init__.py
    │
    ├── 📁 shared/                        # Shared kernel
    │   ├── 📄 __init__.py
    │   ├── 📄 config.py                  # Environment config
    │   ├── 📄 exceptions.py              # Custom exceptions
    │   └── 📄 types.py                   # Shared types/enums
    │
    ├── 📁 infrastructure/                # External services
    │   ├── 📄 __init__.py
    │   └── 📁 ai_services/
    │       ├── 📄 __init__.py
    │       └── 📁 deepgram/              # Deepgram service
    │           ├── 📄 __init__.py
    │           ├── 📄 client.py          # Deepgram API client
    │           ├── 📄 config.py          # Deepgram configuration
    │           └── 📄 types.py           # Response models
    │
    └── 📁 api/                           # HTTP layer
        ├── 📄 __init__.py
        ├── 📄 main.py                    # FastAPI app
        └── 📁 v1/                        # API v1
            ├── 📄 __init__.py
            ├── 📄 router.py              # Main v1 router
            ├── 📄 health.py              # Health check
            └── 📄 speech.py              # Speech endpoints
```

## File Descriptions

### Root Level

- **README.md** - Complete project documentation
- **QUICKSTART.md** - Fast setup guide for developers
- **requirements.txt** - Python package dependencies
- **requirements-dev.txt** - Development tools (testing, linting)
- **.env.example** - Template for environment variables
- **.gitignore** - Files to exclude from Git
- **test_setup.py** - Verifies configuration and dependencies
- **run.sh** - Convenience script to start the server

### src/shared/

Shared utilities and configurations used across the application.

- **config.py** - Loads environment variables using Pydantic
- **exceptions.py** - Custom exception classes
- **types.py** - Shared enums (AudioFormat, ProcessingStatus, etc.)

### src/infrastructure/ai_services/deepgram/

Deepgram transcription service implementation.

- **client.py** - Main Deepgram API client with transcription methods
- **config.py** - Deepgram-specific configuration options
- **types.py** - Models for Deepgram responses (Transcript, WordInfo, etc.)

### src/api/

HTTP presentation layer with FastAPI.

- **main.py** - FastAPI application entry point
- **v1/router.py** - Combines all v1 endpoints
- **v1/health.py** - Health check endpoint
- **v1/speech.py** - Audio transcription endpoint

## Key Features Implemented

✅ **Modular DDD Architecture**
- Clean separation of concerns
- Infrastructure layer for external services
- Shared kernel for common utilities

✅ **Deepgram Integration**
- File and buffer transcription
- Filler word detection
- Speaker diarization support
- Customizable configuration

✅ **FastAPI REST API**
- Automatic OpenAPI docs
- Async request handling
- File upload support
- CORS middleware

✅ **Configuration Management**
- Environment-based config
- Type-safe settings with Pydantic
- Sensible defaults

✅ **Error Handling**
- Custom exception hierarchy
- Proper HTTP status codes
- Detailed error messages

## Coming Next

The structure is ready to add:

- 📁 `domain/` - Business logic (speech analysis, metrics)
- 📁 `application/` - Use cases and commands
- 📁 `storage/` - S3 integration for audio files
- 📁 `queue/` - Redis/Celery for async processing
- 📁 `workers/` - Background task workers
- 📁 `tests/` - Unit and integration tests
