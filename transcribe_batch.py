#!/usr/bin/env python3
"""
Batch transcription tool for processing multiple audio files
"""

import argparse
import sys
import os
from pathlib import Path
import whisper
import torch
from tqdm import tqdm
import json
from datetime import datetime

import config


def get_audio_files(directory):
    """Get all audio files from the directory."""
    audio_files = []
    dir_path = Path(directory)

    if not dir_path.exists():
        print(f"Error: Directory not found: {directory}")
        sys.exit(1)

    for ext in config.SUPPORTED_AUDIO_FORMATS:
        audio_files.extend(dir_path.glob(f"*{ext}"))

    return sorted(audio_files)


def get_device():
    """Detect and return the best available device."""
    if torch.cuda.is_available():
        device = "cuda"
        gpu_name = torch.cuda.get_device_name(0)
        print(f"✓ NVIDIA GPU detected: {gpu_name}")
    elif torch.backends.mps.is_available():
        # MPS has compatibility issues with Whisper
        device = "cpu"
        print("✓ Apple Silicon detected - using optimized CPU")
    else:
        device = "cpu"
        print("✓ Using CPU")
    return device


def transcribe_batch(model, audio_files, output_dir, language=None, format_type="txt"):
    """Transcribe multiple audio files."""
    results = []
    failed = []

    print(f"\nProcessing {len(audio_files)} files...")

    for audio_file in tqdm(audio_files, desc="Transcribing"):
        try:
            # Transcribe
            options = {
                "language": language,
                "verbose": False,
                "fp16": config.ENABLE_FP16 and torch.cuda.is_available()  # Only use FP16 with CUDA
            }
            options = {k: v for k, v in options.items() if v is not None}

            result = model.transcribe(str(audio_file), **options)

            # Save output
            output_file = output_dir / f"{audio_file.stem}.{format_type}"
            save_output(result, output_file, format_type)

            results.append({
                "file": audio_file.name,
                "status": "success",
                "output": str(output_file)
            })

        except Exception as e:
            failed.append({
                "file": audio_file.name,
                "error": str(e)
            })
            print(f"\n✗ Failed to process {audio_file.name}: {e}")

    return results, failed


def save_output(result, output_file, format_type):
    """Save transcription result."""
    if format_type == "txt":
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result["text"])
    elif format_type == "json":
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
    elif format_type in ["srt", "vtt"]:
        # Simplified subtitle format
        with open(output_file, "w", encoding="utf-8") as f:
            if format_type == "vtt":
                f.write("WEBVTT\n\n")
            for i, segment in enumerate(result["segments"], start=1):
                if format_type == "srt":
                    f.write(f"{i}\n")
                start = format_timestamp(segment["start"])
                end = format_timestamp(segment["end"])
                text = segment["text"].strip()
                f.write(f"{start} --> {end}\n{text}\n\n")


def format_timestamp(seconds):
    """Format seconds to timestamp."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def save_summary(results, failed, output_dir):
    """Save processing summary."""
    summary_file = output_dir / f"summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    summary = {
        "total": len(results) + len(failed),
        "successful": len(results),
        "failed": len(failed),
        "results": results,
        "failures": failed
    }

    with open(summary_file, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"\n✓ Summary saved to: {summary_file}")


def main():
    parser = argparse.ArgumentParser(
        description="Batch transcribe audio files in a directory",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python transcribe_batch.py ./audio_files
  python transcribe_batch.py ./audio_files --model medium --output ./transcripts
  python transcribe_batch.py ./audio_files --language zh --format srt
        """
    )

    parser.add_argument("input_dir", help="Directory containing audio files")
    parser.add_argument("--model", default=config.DEFAULT_MODEL,
                       choices=config.AVAILABLE_MODELS,
                       help=f"Model size (default: {config.DEFAULT_MODEL})")
    parser.add_argument("--language", default=None,
                       help="Language code (e.g., zh, en)")
    parser.add_argument("--output", default=None,
                       help="Output directory (default: <input_dir>/transcripts)")
    parser.add_argument("--format", default=config.DEFAULT_OUTPUT_FORMAT,
                       choices=config.OUTPUT_FORMATS,
                       help=f"Output format (default: {config.DEFAULT_OUTPUT_FORMAT})")

    args = parser.parse_args()

    # Get audio files
    audio_files = get_audio_files(args.input_dir)

    if not audio_files:
        print(f"No audio files found in: {args.input_dir}")
        print(f"Supported formats: {', '.join(config.SUPPORTED_AUDIO_FORMATS)}")
        sys.exit(1)

    print(f"Found {len(audio_files)} audio files")

    # Create output directory
    if args.output is None:
        output_dir = Path(args.input_dir) / "transcripts"
    else:
        output_dir = Path(args.output)

    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Output directory: {output_dir}")

    # Load model
    device = get_device()
    print(f"\nLoading Whisper model: {args.model}")
    model = whisper.load_model(args.model, device=device)
    print("✓ Model loaded successfully")

    # Process files
    results, failed = transcribe_batch(
        model, audio_files, output_dir, args.language, args.format
    )

    # Save summary
    save_summary(results, failed, output_dir)

    # Print summary
    print("\n" + "="*50)
    print("Batch Transcription Summary")
    print("="*50)
    print(f"Total files: {len(audio_files)}")
    print(f"Successful: {len(results)}")
    print(f"Failed: {len(failed)}")
    print("="*50)

    if failed:
        print("\nFailed files:")
        for item in failed:
            print(f"  - {item['file']}: {item['error']}")

    print("\n✓ Batch transcription completed!")


if __name__ == "__main__":
    main()
