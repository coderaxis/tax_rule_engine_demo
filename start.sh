#!/bin/bash

# Tax Rule Evaluation Engine - Quick Start Script

echo "🚀 Starting Tax Rule Evaluation Engine..."
echo "========================================"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment and install dependencies
echo "📦 Installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt

# Run the demo test
echo "🧪 Running demo tests..."
python test_demo.py

echo ""
echo "🌐 Starting FastAPI server..."
echo "   API Documentation: http://localhost:8000/docs"
echo "   Health Check: http://localhost:8000/health"
echo "   Examples: http://localhost:8000/examples"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start the FastAPI server
uvicorn main:app --reload --host 0.0.0.0 --port 8000 