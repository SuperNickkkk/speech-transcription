# 语音转录项目 / Speech Transcription Project

[中文](#中文) | [English](#english)

---

## 中文

基于 OpenAI Whisper 模型的专业语音转录工具，支持 99+ 种语言，包括中文和英文。

### ✨ 特性

- 🎯 **最先进的模型**: 使用 OpenAI Whisper，当前最好的开源语音识别模型
- 🌍 **多语言支持**: 支持中文、英文等 99+ 种语言，自动语言检测
- ⚡ **GPU 加速**: 自动检测并使用 GPU，速度提升 10-100 倍
- 📝 **多种格式**: 支持 MP3, WAV, M4A, FLAC 等多种音频格式
- 🎚️ **灵活配置**: 5 种模型大小可选，平衡速度和准确度
- 📊 **多种输出**: 支持 TXT, JSON, SRT, VTT 字幕格式
- 🔄 **批量处理**: 一次处理整个文件夹的音频文件

### 📋 系统要求

- Python 3.8 或更高版本
- FFmpeg（音频处理必需）
- 4GB+ RAM（推荐 8GB）
- （可选）NVIDIA GPU + CUDA 用于加速

### 🚀 快速开始

#### 1. 安装 FFmpeg

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update && sudo apt install ffmpeg
```

**Windows:**
从 [ffmpeg.org](https://ffmpeg.org/download.html) 下载并添加到 PATH

#### 2. 设置项目

```bash
cd speech-transcription
chmod +x setup.sh
./setup.sh
```

或手动设置：

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

### 📖 使用方法

#### 基本用法

```bash
# 激活虚拟环境
source venv/bin/activate

# 转录音频文件
python transcribe.py your_audio.mp3
```

#### 高级选项

```bash
# 指定模型大小
python transcribe.py audio.mp3 --model medium

# 指定语言（中文）
python transcribe.py audio.mp3 --language zh

# 指定输出文件
python transcribe.py audio.mp3 --output transcript.txt

# 生成字幕文件
python transcribe.py audio.mp3 --format srt

# 显示详细进度
python transcribe.py audio.mp3 --verbose
```

#### 批量处理

```bash
# 处理整个文件夹
python transcribe_batch.py ./audio_folder

# 指定输出目录
python transcribe_batch.py ./audio_folder --output ./transcripts

# 使用更大的模型
python transcribe_batch.py ./audio_folder --model large --language zh
```

### 🎛️ 模型选择

| 模型 | 参数量 | 显存需求 | 相对速度 | 准确度 | 推荐用途 |
|------|--------|----------|----------|--------|----------|
| tiny | 39M | ~1GB | 最快 | 较低 | 快速测试 |
| base | 74M | ~1GB | 很快 | 良好 | **CPU 用户推荐** |
| small | 244M | ~2GB | 快 | 很好 | CPU/GPU 通用 |
| medium | 769M | ~5GB | 中等 | 优秀 | **GPU 用户推荐** |
| large | 1550M | ~10GB | 较慢 | 最佳 | 最高准确度需求 |

**性能参考**（base 模型）：
- CPU: 约 0.1x 实时速度（10分钟音频需要约100分钟）
- GPU: 约 5-10x 实时速度（10分钟音频需要1-2分钟）

### 🌐 支持的语言

Whisper 支持 99+ 种语言，包括但不限于：

- 中文 (zh) - Mandarin Chinese
- 英语 (en) - English
- 日语 (ja) - Japanese
- 韩语 (ko) - Korean
- 西班牙语 (es) - Spanish
- 法语 (fr) - French
- 德语 (de) - German
- 俄语 (ru) - Russian
- 阿拉伯语 (ar) - Arabic
- 葡萄牙语 (pt) - Portuguese

不指定语言时会自动检测。

### 📁 支持的音频格式

- **音频**: MP3, WAV, M4A, FLAC, OGG, WMA
- **视频**: MP4, AVI, MKV（自动提取音频）

### 💡 使用技巧

1. **首次运行**: 第一次使用时会自动下载模型（约 150MB），之后会使用缓存
2. **GPU 加速**: 如果有 NVIDIA GPU，会自动使用，无需配置
3. **长音频**: 对于很长的音频文件，建议使用 `medium` 或 `large` 模型以获得更好的准确度
4. **批量处理**: 使用 `transcribe_batch.py` 可以一次处理多个文件，自动生成处理报告

### 🔧 故障排除

**问题: "FFmpeg not found"**
- 确保已安装 FFmpeg 并添加到系统 PATH

**问题: 内存不足**
- 使用更小的模型（tiny 或 base）
- 处理较短的音频片段

**问题: GPU 未被使用**
- 检查 CUDA 是否正确安装
- 运行 `python -c "import torch; print(torch.cuda.is_available())"` 检查

**问题: 转录不准确**
- 尝试使用更大的模型（medium 或 large）
- 指定正确的语言代码
- 确保音频质量良好

---

## English

Professional speech transcription tool based on OpenAI Whisper model, supporting 99+ languages including Chinese and English.

### ✨ Features

- 🎯 **State-of-the-art Model**: Uses OpenAI Whisper, the best open-source speech recognition model
- 🌍 **Multi-language Support**: Supports Chinese, English, and 99+ other languages with auto-detection
- ⚡ **GPU Acceleration**: Automatic GPU detection and usage, 10-100x faster
- 📝 **Multiple Formats**: Supports MP3, WAV, M4A, FLAC, and more
- 🎚️ **Flexible Configuration**: 5 model sizes to balance speed and accuracy
- 📊 **Various Outputs**: Supports TXT, JSON, SRT, VTT subtitle formats
- 🔄 **Batch Processing**: Process entire folders of audio files at once

### 📋 System Requirements

- Python 3.8 or higher
- FFmpeg (required for audio processing)
- 4GB+ RAM (8GB recommended)
- (Optional) NVIDIA GPU + CUDA for acceleration

### 🚀 Quick Start

#### 1. Install FFmpeg

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update && sudo apt install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH

#### 2. Setup Project

```bash
cd speech-transcription
chmod +x setup.sh
./setup.sh
```

Or manual setup:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### 📖 Usage

#### Basic Usage

```bash
# Activate virtual environment
source venv/bin/activate

# Transcribe audio file
python transcribe.py your_audio.mp3
```

#### Advanced Options

```bash
# Specify model size
python transcribe.py audio.mp3 --model medium

# Specify language (Chinese)
python transcribe.py audio.mp3 --language zh

# Specify output file
python transcribe.py audio.mp3 --output transcript.txt

# Generate subtitle file
python transcribe.py audio.mp3 --format srt

# Show detailed progress
python transcribe.py audio.mp3 --verbose
```

#### Batch Processing

```bash
# Process entire folder
python transcribe_batch.py ./audio_folder

# Specify output directory
python transcribe_batch.py ./audio_folder --output ./transcripts

# Use larger model
python transcribe_batch.py ./audio_folder --model large --language zh
```

### 🎛️ Model Selection

| Model | Parameters | VRAM | Speed | Accuracy | Recommended For |
|-------|-----------|------|-------|----------|-----------------|
| tiny | 39M | ~1GB | Fastest | Low | Quick testing |
| base | 74M | ~1GB | Fast | Good | **CPU users** |
| small | 244M | ~2GB | Medium | Better | CPU/GPU general |
| medium | 769M | ~5GB | Slow | Very Good | **GPU users** |
| large | 1550M | ~10GB | Slowest | Best | Highest accuracy |

**Performance Reference** (base model):
- CPU: ~0.1x realtime (10min audio = ~100min processing)
- GPU: ~5-10x realtime (10min audio = 1-2min processing)

### 🌐 Supported Languages

Whisper supports 99+ languages including:

- Chinese (zh) - 中文
- English (en)
- Japanese (ja) - 日本語
- Korean (ko) - 한국어
- Spanish (es) - Español
- French (fr) - Français
- German (de) - Deutsch
- Russian (ru) - Русский
- Arabic (ar) - العربية
- Portuguese (pt) - Português

Auto-detection when language is not specified.

### 📁 Supported Audio Formats

- **Audio**: MP3, WAV, M4A, FLAC, OGG, WMA
- **Video**: MP4, AVI, MKV (audio will be extracted)

### 💡 Tips

1. **First Run**: Model will be downloaded automatically (~150MB), then cached
2. **GPU Acceleration**: Automatically used if NVIDIA GPU is available
3. **Long Audio**: Use `medium` or `large` model for better accuracy on long files
4. **Batch Processing**: Use `transcribe_batch.py` to process multiple files with automatic reporting

### 🔧 Troubleshooting

**Issue: "FFmpeg not found"**
- Ensure FFmpeg is installed and added to system PATH

**Issue: Out of memory**
- Use smaller model (tiny or base)
- Process shorter audio segments

**Issue: GPU not being used**
- Check if CUDA is properly installed
- Run `python -c "import torch; print(torch.cuda.is_available())"` to verify

**Issue: Inaccurate transcription**
- Try larger model (medium or large)
- Specify correct language code
- Ensure good audio quality

---

## 📄 License

This project uses OpenAI Whisper, which is released under the MIT License.

## 🙏 Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) - The amazing speech recognition model
- [PyTorch](https://pytorch.org/) - Deep learning framework

## 📞 Support

For issues and questions, please check the troubleshooting section above or refer to the [Whisper documentation](https://github.com/openai/whisper).
