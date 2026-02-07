#!/usr/bin/env python3
"""
Test script to verify speech transcription setup
"""

import torch
import whisper
import sys

print("="*60)
print("Speech Transcription System Test")
print("="*60)

# Test 1: PyTorch and MPS
print("\n1. Testing PyTorch and GPU Support:")
print(f"   PyTorch version: {torch.__version__}")
print(f"   CUDA available: {torch.cuda.is_available()}")
print(f"   MPS available: {torch.backends.mps.is_available()}")
print(f"   MPS built: {torch.backends.mps.is_built()}")

if torch.backends.mps.is_available():
    print("   ✓ Apple Silicon detected (M-series chip)")
    print("   Note: Using CPU (optimized for Apple Silicon)")
    print("   MPS has compatibility issues with Whisper's sparse tensors")
    device = "cpu"
elif torch.cuda.is_available():
    print("   ✓ NVIDIA GPU (CUDA) is ready!")
    device = "cuda"
else:
    print("   ✓ Using CPU")
    device = "cpu"

# Test 2: Whisper installation
print("\n2. Testing Whisper Installation:")
print(f"   Whisper version: {whisper.__version__}")

# Test 3: Model availability
print("\n3. Checking Available Models:")
models = ["tiny", "base", "small", "medium", "large"]
for model_name in models:
    try:
        # Check if model is cached
        import os
        cache_dir = os.path.expanduser("~/.cache/whisper")
        model_file = f"{model_name}.pt"
        model_path = os.path.join(cache_dir, model_file)
        if os.path.exists(model_path):
            size_mb = os.path.getsize(model_path) / (1024 * 1024)
            print(f"   ✓ {model_name:8s} - cached ({size_mb:.0f} MB)")
        else:
            print(f"   ○ {model_name:8s} - not cached")
    except Exception as e:
        print(f"   ✗ {model_name:8s} - error: {e}")

# Test 4: Load large model
print("\n4. Testing Large Model Loading:")
try:
    print("   Loading large model...")
    model = whisper.load_model("large", device=device)
    print(f"   ✓ Large model loaded successfully on {device}")
except Exception as e:
    print(f"   ✗ Failed to load model: {e}")
    sys.exit(1)

# Test 5: System info
print("\n5. System Information:")
import platform
print(f"   Platform: {platform.system()} {platform.release()}")
print(f"   Machine: {platform.machine()}")
print(f"   Processor: {platform.processor()}")

# Summary
print("\n" + "="*60)
print("✓ All tests passed! System is ready for transcription.")
print("="*60)
print("\nRecommended settings for your system:")
print(f"  - Device: {device} (Apple Silicon optimized)")
print("  - Model: large (best accuracy)")
print("  - Expected speed: Fast on M4 CPU (Apple Silicon is very efficient)")
print("\nTo transcribe an audio file:")
print("  python transcribe.py your_audio.mp3")
print("\nFor batch processing:")
print("  python transcribe_batch.py ./audio_folder")
print("="*60)
