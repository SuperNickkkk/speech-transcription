# Examples / 示例

This directory contains example audio files and their transcriptions.

## 使用示例 / Usage Examples

### 1. 基本转录 / Basic Transcription

Place your audio files in this directory and run:

```bash
cd ..
python transcribe.py examples/your_audio.mp3
```

### 2. 批量处理 / Batch Processing

Process all audio files in this directory:

```bash
cd ..
python transcribe_batch.py examples/
```

The transcripts will be saved in `examples/transcripts/`

### 3. 测试不同模型 / Test Different Models

```bash
# Fast but less accurate
python transcribe.py examples/your_audio.mp3 --model tiny

# Balanced (recommended)
python transcribe.py examples/your_audio.mp3 --model base

# High accuracy (requires more time/GPU)
python transcribe.py examples/your_audio.mp3 --model large
```

### 4. 生成字幕 / Generate Subtitles

```bash
# SRT format (for most video players)
python transcribe.py examples/your_audio.mp3 --format srt

# VTT format (for web players)
python transcribe.py examples/your_audio.mp3 --format vtt
```

## 获取测试音频 / Get Test Audio

You can use your own audio files or download free samples from:

- [Free Sound](https://freesound.org/)
- [BBC Sound Effects](https://sound-effects.bbcrewind.co.uk/)
- Record your own voice using your phone or computer

## 支持的格式 / Supported Formats

- Audio: MP3, WAV, M4A, FLAC, OGG, WMA
- Video: MP4, AVI, MKV (audio will be extracted)

## 提示 / Tips

1. **音频质量 / Audio Quality**: Better audio quality = better transcription accuracy
2. **文件大小 / File Size**: Start with shorter files (< 5 minutes) for testing
3. **语言 / Language**: Specify language for better accuracy: `--language zh` or `--language en`
4. **模型选择 / Model Selection**:
   - CPU users: use `base` or `small`
   - GPU users: use `medium` or `large`

## 示例输出 / Example Output

After transcription, you'll find:

```
examples/
├── your_audio.mp3          # Original audio
├── your_audio.txt          # Transcription text
└── transcripts/            # Batch processing output
    ├── file1.txt
    ├── file2.txt
    └── summary_20260206_120000.json
```

Happy transcribing! 🎙️
