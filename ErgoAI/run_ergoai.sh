#!/bin/bash

# ErgoAI Launcher Script

echo "========================================"
echo "  ErgoAI - Posture Monitoring System"
echo "========================================"
echo

# Check if virtual environment exists
if [ ! -d "../.venv" ]; then
    echo "Error: Virtual environment not found at ../.venv"
    echo "Please create a virtual environment first:"
    echo "  python -m venv ../.venv"
    echo "  source ../.venv/bin/activate"
    echo "  pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source ../.venv/bin/activate

# Check if YOLO model exists
if [ ! -f "../yolo26n-pose.pt" ]; then
    echo "Warning: YOLO model not found at ../yolo26n-pose.pt"
    echo "Please ensure the model file exists or update MODEL_PATH in config/settings.py"
    echo
fi

# Run the application
echo "Starting ErgoAI..."
echo
cd src
python main.py

# Deactivate virtual environment
deactivate
