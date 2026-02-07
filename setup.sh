#!/bin/bash

# Speech Transcription Project Setup Script
# This script automates the setup process

set -e  # Exit on error

echo "=================================="
echo "Speech Transcription Setup"
echo "=================================="
echo ""

# Check Python version
echo "Checking Python version..."
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "✓ Found Python $PYTHON_VERSION"

# Check if Python version is 3.8 or higher
REQUIRED_VERSION="3.8"
if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo "Error: Python 3.8 or higher is required"
    exit 1
fi

# Check FFmpeg
echo ""
echo "Checking FFmpeg..."
if ! command -v ffmpeg &> /dev/null; then
    echo "⚠ Warning: FFmpeg is not installed"
    echo ""
    echo "FFmpeg is required for audio processing. Please install it:"
    echo "  macOS:   brew install ffmpeg"
    echo "  Ubuntu:  sudo apt install ffmpeg"
    echo "  Windows: Download from https://ffmpeg.org/download.html"
    echo ""
    read -p "Continue without FFmpeg? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    FFMPEG_VERSION=$(ffmpeg -version | head -n1 | cut -d' ' -f3)
    echo "✓ Found FFmpeg $FFMPEG_VERSION"
fi

# Create virtual environment
echo ""
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists"
    read -p "Recreate it? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf venv
        python3 -m venv venv
        echo "✓ Virtual environment recreated"
    fi
else
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo "✓ pip upgraded"

# Install dependencies
echo ""
echo "Installing dependencies..."
echo "This may take a few minutes..."
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "✗ Failed to install dependencies"
    exit 1
fi

# Check GPU availability
echo ""
echo "Checking GPU availability..."
GPU_AVAILABLE=$(python3 -c "import torch; print(torch.cuda.is_available())" 2>/dev/null || echo "false")

if [ "$GPU_AVAILABLE" = "True" ]; then
    GPU_NAME=$(python3 -c "import torch; print(torch.cuda.get_device_name(0))" 2>/dev/null)
    echo "✓ GPU detected: $GPU_NAME"
    echo "  Transcription will be accelerated!"
else
    echo "✓ No GPU detected (will use CPU)"
    echo "  Consider using 'base' or 'small' model for better performance"
fi

# Test Whisper installation
echo ""
echo "Testing Whisper installation..."
python3 -c "import whisper; print('✓ Whisper version:', whisper.__version__)" 2>/dev/null

if [ $? -ne 0 ]; then
    echo "✗ Whisper test failed"
    exit 1
fi

# Create examples directory
echo ""
echo "Creating examples directory..."
mkdir -p examples
echo "✓ Examples directory created"

# Download a small model for testing (optional)
echo ""
read -p "Download base model now? (~150MB) (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Downloading base model..."
    python3 -c "import whisper; whisper.load_model('base')"
    echo "✓ Base model downloaded and cached"
fi

# Make scripts executable
chmod +x transcribe.py transcribe_batch.py

# Print success message
echo ""
echo "=================================="
echo "✓ Setup completed successfully!"
echo "=================================="
echo ""
echo "Next steps:"
echo "  1. Activate the virtual environment:"
echo "     source venv/bin/activate"
echo ""
echo "  2. Transcribe an audio file:"
echo "     python transcribe.py your_audio.mp3"
echo ""
echo "  3. For batch processing:"
echo "     python transcribe_batch.py ./audio_folder"
echo ""
echo "  4. For help:"
echo "     python transcribe.py --help"
echo ""
echo "Enjoy transcribing! 🎙️"
