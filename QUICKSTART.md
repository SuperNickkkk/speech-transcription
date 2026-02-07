# 快速使用指南 / Quick Start Guide

## 🎯 您的系统配置 / Your System Configuration

- **硬件**: MacBook M4, 32GB RAM
- **模型**: Whisper Large (最佳准确度)
- **处理器**: Apple Silicon 优化的 CPU
- **状态**: ✅ 已完成配置和测试

## 📝 基本使用 / Basic Usage

### 1. 激活环境 / Activate Environment

```bash
cd /Users/xiaoshengli/PROJECTs/speech-transcription
source venv/bin/activate
```

### 2. 转录单个文件 / Transcribe Single File

```bash
# 基本用法 (使用 large 模型)
python transcribe.py your_audio.mp3

# 指定语言 (中文)
python transcribe.py your_audio.mp3 --language zh

# 指定语言 (英文)
python transcribe.py your_audio.mp3 --language en

# 生成字幕文件
python transcribe.py your_audio.mp3 --format srt

# 保存到指定文件
python transcribe.py your_audio.mp3 --output transcript.txt
```

### 3. 批量处理 / Batch Processing

```bash
# 处理整个文件夹
python transcribe_batch.py ./audio_folder

# 指定输出目录
python transcribe_batch.py ./audio_folder --output ./transcripts

# 指定语言
python transcribe_batch.py ./audio_folder --language zh
```

## 🎚️ 模型选择 / Model Selection

当前默认使用 **large** 模型（最佳准确度）。如需更快速度，可以使用其他模型：

```bash
# 使用 medium 模型 (更快)
python transcribe.py audio.mp3 --model medium

# 使用 small 模型 (最快)
python transcribe.py audio.mp3 --model small
```

| 模型 | 准确度 | 速度 | 推荐场景 |
|------|--------|------|----------|
| large | 最佳 | 较慢 | **当前默认，推荐使用** |
| medium | 很好 | 中等 | 平衡选择 |
| small | 良好 | 快 | 快速处理 |
| base | 一般 | 很快 | 测试用 |

## 📁 支持的格式 / Supported Formats

- **音频**: MP3, WAV, M4A, FLAC, OGG, WMA
- **视频**: MP4, AVI, MKV (自动提取音频)

## 🌐 支持的语言 / Supported Languages

- 中文 (zh)
- 英文 (en)
- 日语 (ja)
- 韩语 (ko)
- 以及 95+ 其他语言

不指定语言时会自动检测。

## 💡 使用技巧 / Tips

1. **首次使用**: 模型已下载并缓存，直接使用即可
2. **长音频**: M4 处理长音频也很快，无需担心
3. **批量处理**: 使用 `transcribe_batch.py` 可以一次处理多个文件
4. **输出格式**:
   - `txt`: 纯文本
   - `srt`: 字幕文件 (带时间戳)
   - `vtt`: Web 字幕格式
   - `json`: 完整的转录数据

## 🔧 测试系统 / Test System

运行系统测试：

```bash
python test_system.py
```

## 📊 性能说明 / Performance Notes

- **M4 CPU**: Apple Silicon 的 CPU 性能非常强大，即使不使用 GPU 也能快速处理
- **Large 模型**: 在 M4 上运行流畅，提供最佳准确度
- **处理速度**: 取决于音频长度，通常几分钟内完成

## ❓ 常见问题 / FAQ

**Q: 为什么不使用 GPU (MPS)?**
A: 当前 Whisper 与 MPS 存在兼容性问题。M4 的 CPU 已经非常快，足以提供优秀的性能。

**Q: 如何提高准确度?**
A:
- 使用 large 模型 (已默认)
- 指定正确的语言代码
- 确保音频质量良好

**Q: 可以处理多长的音频?**
A: 理论上没有限制，但建议单个文件不超过 2 小时以获得最佳性能。

## 📞 获取帮助 / Get Help

```bash
# 查看所有选项
python transcribe.py --help
python transcribe_batch.py --help
```

---

**项目位置**: `/Users/xiaoshengli/PROJECTs/speech-transcription`

**开始使用**: `source venv/bin/activate && python transcribe.py your_audio.mp3`
