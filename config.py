"""
Configuration settings for the speech transcription project.
"""

import os
from pathlib import Path

# Model settings
DEFAULT_MODEL = "large"  # Using large model for best accuracy (suitable for M4 with 32GB RAM)
AVAILABLE_MODELS = ["tiny", "base", "small", "medium", "large"]

# Model specifications
MODEL_SPECS = {
    "tiny": {"params": "39M", "vram": "~1GB", "speed": "fastest", "accuracy": "low"},
    "base": {"params": "74M", "vram": "~1GB", "speed": "fast", "accuracy": "good"},
    "small": {"params": "244M", "vram": "~2GB", "speed": "medium", "accuracy": "better"},
    "medium": {"params": "769M", "vram": "~5GB", "speed": "slow", "accuracy": "very good"},
    "large": {"params": "1550M", "vram": "~10GB", "speed": "slowest", "accuracy": "best"},
}

# Cache directory for models
CACHE_DIR = Path.home() / ".cache" / "whisper"

# Supported audio formats
SUPPORTED_AUDIO_FORMATS = [
    ".mp3", ".wav", ".m4a", ".flac", ".ogg", ".wma",
    ".mp4", ".avi", ".mkv"  # Video formats (audio will be extracted)
]

# Output formats
OUTPUT_FORMATS = ["txt", "srt", "vtt", "json"]
DEFAULT_OUTPUT_FORMAT = "txt"

# Language settings
DEFAULT_LANGUAGE = None  # Auto-detect
SUPPORTED_LANGUAGES = {
    "zh": "Chinese",
    "en": "English",
    "ja": "Japanese",
    "ko": "Korean",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    # Whisper supports 99+ languages
}

# Processing settings
ENABLE_FP16 = True  # Use FP16 for faster GPU processing
VERBOSE = False
