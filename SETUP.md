# Step-by-Step Setup Instructions

Follow these exact steps to get your Speech Coach API running.

## ✅ Step 1: Verify Project Structure

You should already have these files and folders:

```
speech-coach-api/
├── src/
├── requirements.txt
├── requirements-dev.txt
├── .env.example
├── .gitignore
├── README.md
├── QUICKSTART.md
├── test_setup.py
└── run.sh
```

If anything is missing, stop and check your setup.

## ✅ Step 2: Create Virtual Environment

From the `speech-coach-api` directory:

```bash
python -m venv venv
```

This creates a `venv/` folder (which is in `.gitignore`).

## ✅ Step 3: Activate Virtual Environment

### macOS/Linux:
```bash
source venv/bin/activate
```

### Windows:
```bash
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt.

## ✅ Step 4: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

This will take 2-3 minutes. You'll see lots of packages installing.

## ✅ Step 5: Get Deepgram API Key

1. Go to https://console.deepgram.com/
2. Sign up or log in
3. Go to "API Keys" section
4. Create a new API key
5. Copy it (you'll need it in the next step)

## ✅ Step 6: Configure Environment

```bash
cp .env.example .env
```

Edit `.env` with your favorite editor:

```bash
nano .env
# or
vim .env
# or
code .env
```

Replace `your-deepgram-api-key-here` with your actual API key:

```env
DEEPGRAM_API_KEY=abc123your-actual-key-here
```

Save and close the file.

## ✅ Step 7: Test Configuration

```bash
python test_setup.py
```

You should see:

```
============================================================
Speech Coach API - Deepgram Test
============================================================

✓ Testing configuration...
  Environment: development
  Debug mode: True
  API key configured: Yes

✓ Testing Deepgram service initialization...
  ✓ Service initialized successfully

✓ Testing Deepgram configuration...
  Model: nova-2
  Language: en
  Filler words: True

============================================================
All tests passed! ✓
============================================================
```

If you see any errors, check your `.env` file.

## ✅ Step 8: Start the Server

### Option A: Using the run script
```bash
./run.sh
```

### Option B: Direct command
```bash
python -m uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:

```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

## ✅ Step 9: Test the API

### In your browser:
Go to http://localhost:8000/docs

You should see the Swagger UI with your API documentation.

### With curl:
```bash
curl http://localhost:8000/api/v1/health
```

Should return:
```json
{
  "status": "ok",
  "service": "Speech Coach API"
}
```

## ✅ Step 10: Test Transcription

### Get a sample audio file:

```bash
# Download a short audio sample
curl -O https://www2.cs.uic.edu/~i101/SoundFiles/gettysburg10.wav
```

### Transcribe it:

```bash
curl -X POST "http://localhost:8000/api/v1/speech/transcribe?language=en&detect_filler_words=true" \
  -F "file=@gettysburg10.wav"
```

You should get back a JSON response with the transcription!

## 🎉 Success!

Your API is now running. You can:

1. **Use the Swagger UI**: http://localhost:8000/docs
2. **Make API calls** from your code
3. **Start building** your frontend

## Common Issues

### "ModuleNotFoundError: No module named 'src'"
- Make sure you're in the `speech-coach-api` directory
- Make sure virtual environment is activated
- Try: `pip install -e .` or run from root with full path

### "Deepgram API key not configured"
- Check `.env` file exists (not `.env.example`)
- Check the API key has no spaces or quotes
- Restart the server after editing `.env`

### "Address already in use"
- Another process is using port 8000
- Kill it: `lsof -ti:8000 | xargs kill -9`
- Or use a different port: `python -m uvicorn src.api.main:app --reload --port 8001`

### Package installation fails
- Update pip: `pip install --upgrade pip`
- Try: `pip install -r requirements.txt --no-cache-dir`
- Check your Python version: `python --version` (need 3.11+)

## Next Steps

- Read `README.md` for detailed documentation
- Check `STRUCTURE.md` to understand the project layout
- Look at `src/api/v1/speech.py` to see how endpoints work
- Start adding your business logic in the `domain/` folder (to be created)

## Getting Help

Check the logs in your terminal where the server is running. Most errors will be clearly explained there.
