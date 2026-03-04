#!/bin/bash

# Quick start script for development

echo "Starting Speech Coach API..."
echo ""

# Check if virtual environment is activated
if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo "⚠️  Virtual environment not activated!"
    echo "Run: source venv/bin/activate"
    echo ""
    exit 1
fi

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found!"
    echo "Run: cp .env.example .env"
    echo "Then edit .env with your Deepgram API key"
    echo ""
    exit 1
fi

# Start the server
echo "🚀 Starting FastAPI server..."
echo "📚 API Docs: http://localhost:8000/docs"
echo ""

python -m uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
