#!/usr/bin/env python3
"""
Speech Transcription Tool using OpenAI Whisper
Supports multiple languages including Chinese and English
"""

import argparse
import sys
import os
from pathlib import Path
import whisper
import torch
from tqdm import tqdm
import json

import config


def check_file_exists(file_path):
    """Check if the audio file exists."""
    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    return True


def check_audio_format(file_path):
    """Check if the file format is supported."""
    ext = Path(file_path).suffix.lower()
    if ext not in config.SUPPORTED_AUDIO_FORMATS:
        print(f"Warning: File format {ext} may not be supported.")
        print(f"Supported formats: {', '.join(config.SUPPORTED_AUDIO_FORMATS)}")
    return True


def get_device():
    """Detect and return the best available device (GPU or CPU)."""
    if torch.cuda.is_available():
        device = "cuda"
        gpu_name = torch.cuda.get_device_name(0)
        print(f"✓ NVIDIA GPU detected: {gpu_name}")
    elif torch.backends.mps.is_available():
        # MPS has compatibility issues with Whisper's sparse tensors
        # Using CPU which is still very fast on Apple Silicon
        device = "cpu"
        print("✓ Apple Silicon detected (M-series chip)")
        print("  Using CPU (optimized for Apple Silicon)")
    else:
        device = "cpu"
        print("✓ Using CPU")
    return device


def load_model(model_name, device):
    """Load the Whisper model."""
    print(f"\nLoading Whisper model: {model_name}")
    if model_name not in config.AVAILABLE_MODELS:
        print(f"Error: Invalid model '{model_name}'")
        print(f"Available models: {', '.join(config.AVAILABLE_MODELS)}")
        sys.exit(1)

    try:
        model = whisper.load_model(model_name, device=device)
        print(f"✓ Model loaded successfully")
        return model
    except Exception as e:
        print(f"Error loading model: {e}")
        sys.exit(1)


def transcribe_audio(model, audio_file, language=None, verbose=False):
    """Transcribe the audio file."""
    print(f"\nTranscribing: {audio_file}")

    try:
        # Transcribe with options
        options = {
            "language": language,
            "verbose": verbose,
            "fp16": config.ENABLE_FP16 and torch.cuda.is_available()  # Only use FP16 with CUDA
        }

        # Remove None values
        options = {k: v for k, v in options.items() if v is not None}

        result = model.transcribe(audio_file, **options)
        return result
    except Exception as e:
        print(f"Error during transcription: {e}")
        sys.exit(1)


def save_output(result, output_file, format_type):
    """Save the transcription result to a file."""
    try:
        if format_type == "txt":
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(result["text"])

        elif format_type == "json":
            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(result, f, ensure_ascii=False, indent=2)

        elif format_type == "srt":
            with open(output_file, "w", encoding="utf-8") as f:
                for i, segment in enumerate(result["segments"], start=1):
                    start = format_timestamp(segment["start"])
                    end = format_timestamp(segment["end"])
                    text = segment["text"].strip()
                    f.write(f"{i}\n{start} --> {end}\n{text}\n\n")

        elif format_type == "vtt":
            with open(output_file, "w", encoding="utf-8") as f:
                f.write("WEBVTT\n\n")
                for segment in result["segments"]:
                    start = format_timestamp(segment["start"])
                    end = format_timestamp(segment["end"])
                    text = segment["text"].strip()
                    f.write(f"{start} --> {end}\n{text}\n\n")

        print(f"✓ Transcription saved to: {output_file}")
    except Exception as e:
        print(f"Error saving output: {e}")
        sys.exit(1)


def format_timestamp(seconds):
    """Format seconds to timestamp (HH:MM:SS,mmm)."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def main():
    parser = argparse.ArgumentParser(
        description="Transcribe audio files using OpenAI Whisper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python transcribe.py audio.mp3
  python transcribe.py audio.mp3 --model medium
  python transcribe.py audio.mp3 --language zh --output transcript.txt
  python transcribe.py audio.mp3 --format srt --verbose
        """
    )

    parser.add_argument("audio_file", help="Path to the audio file to transcribe")
    parser.add_argument("--model", default=config.DEFAULT_MODEL,
                       choices=config.AVAILABLE_MODELS,
                       help=f"Model size (default: {config.DEFAULT_MODEL})")
    parser.add_argument("--language", default=None,
                       help="Language code (e.g., zh, en). Auto-detect if not specified")
    parser.add_argument("--output", default=None,
                       help="Output file path (default: <audio_file>.<format>)")
    parser.add_argument("--format", default=config.DEFAULT_OUTPUT_FORMAT,
                       choices=config.OUTPUT_FORMATS,
                       help=f"Output format (default: {config.DEFAULT_OUTPUT_FORMAT})")
    parser.add_argument("--verbose", action="store_true",
                       help="Show detailed progress during transcription")

    args = parser.parse_args()

    # Validate input file
    check_file_exists(args.audio_file)
    check_audio_format(args.audio_file)

    # Determine output file
    if args.output is None:
        input_path = Path(args.audio_file)
        args.output = input_path.with_suffix(f".{args.format}")

    # Get device and load model
    device = get_device()
    model = load_model(args.model, device)

    # Transcribe
    result = transcribe_audio(model, args.audio_file, args.language, args.verbose)

    # Display result
    print("\n" + "="*50)
    print("Transcription Result:")
    print("="*50)
    print(result["text"])
    print("="*50)

    # Save output
    save_output(result, args.output, args.format)

    # Show detected language if auto-detected
    if args.language is None and "language" in result:
        detected_lang = result["language"]
        print(f"✓ Detected language: {detected_lang}")

    print("\n✓ Transcription completed successfully!")


if __name__ == "__main__":
    main()
