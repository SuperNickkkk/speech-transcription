# Obsidian 语音转录集成使用指南

## 📋 概述

已为您配置好语音转录到 Obsidian 的完整工作流，包括：

1. **Obsidian 集成脚本** - 自动保存转录到 Obsidian vault
2. **Claude Code Skill** - 通过 `/transcribe` 命令快速转录

## 🎯 配置信息

- **Obsidian Vault**: `/Users/xiaoshengli/kepano-obsidian-main`
- **保存目录**: `录音转文字/`
- **转录模型**: Whisper Large (最佳准确度)
- **支持语言**: 中文、英文等 99+ 种语言

## 🚀 使用方法

### 方法 1: 使用 Claude Code Skill (推荐)

在 Claude Code 中直接使用 `/transcribe` 命令：

```bash
# 基本用法
/transcribe audio.mp3

# 指定语言
/transcribe audio.mp3 --language zh

# 自定义笔记名称
/transcribe audio.mp3 --name "团队会议记录"

# 使用不同模型（更快）
/transcribe audio.mp3 --model medium
```

### 方法 2: 直接运行脚本

```bash
cd /Users/xiaoshengli/PROJECTs/speech-transcription
source venv/bin/activate
python transcribe_obsidian.py audio.mp3
```

## 📝 生成的笔记格式

转录完成后，会在 Obsidian 的 `录音转文字/` 目录下创建 Markdown 笔记：

```markdown
---
created: 2026-02-06 22:30:00
tags: [语音转录, 音频笔记]
source: audio.mp3
language: zh
---

# 音频文件名

## 📝 转录内容

[完整的转录文本]

## 📊 元数据

- **原始文件**: audio.mp3
- **转录时间**: 2026-02-06 22:30:00
- **检测语言**: zh
- **转录模型**: Whisper Large

## 🎯 详细时间轴

**[00:00 - 00:15]**
第一段内容...

**[00:15 - 00:30]**
第二段内容...

---

*由 Whisper AI 自动转录*
```

## 🎛️ 可用参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `audio_file` | 音频文件路径（必需） | `audio.mp3` |
| `--language` | 指定语言代码 | `--language zh` |
| `--model` | 模型大小 | `--model medium` |
| `--name` | 自定义笔记名称 | `--name "会议记录"` |

## 📁 支持的文件格式

### 音频格式
- MP3, WAV, M4A, FLAC, OGG, WMA

### 视频格式（自动提取音频）
- MP4, AVI, MKV

## 💡 使用技巧

### 1. 快速转录
```bash
/transcribe recording.mp3
```

### 2. 中文音频
```bash
/transcribe 会议录音.mp3 --language zh
```

### 3. 英文音频
```bash
/transcribe meeting.mp3 --language en
```

### 4. 自定义笔记名称
```bash
/transcribe audio.mp3 --name "2026年Q1季度会议"
```

### 5. 使用更快的模型
```bash
# medium 模型 - 速度更快，准确度略低
/transcribe audio.mp3 --model medium

# small 模型 - 最快
/transcribe audio.mp3 --model small
```

## 🔧 Skill 配置文件

Skill 配置位于: `~/.claude/skills/transcribe.yaml`

如需修改配置（如更改 Obsidian vault 路径），编辑此文件。

## 📊 工作流程

1. **调用 Skill**: 使用 `/transcribe` 命令
2. **加载模型**: 自动加载 Whisper Large 模型
3. **转录音频**: AI 处理音频内容
4. **生成笔记**: 创建格式化的 Markdown 笔记
5. **保存到 Obsidian**: 自动保存到 `录音转文字/` 目录
6. **完成**: 在 Obsidian 中查看结果

## 🎯 特色功能

### 1. 自动时间戳
每个笔记都包含创建时间和详细的时间轴

### 2. Obsidian 标签
自动添加 `#语音转录` 和 `#音频笔记` 标签

### 3. 元数据
包含原始文件名、语言、模型等信息

### 4. 时间轴分段
按时间段显示转录内容，方便定位

### 5. 防重名
文件名自动添加时间戳，避免覆盖

## 🌟 示例场景

### 场景 1: 会议记录
```bash
/transcribe 团队会议_20260206.mp3 --language zh --name "产品规划会议"
```

### 场景 2: 播客转录
```bash
/transcribe podcast_episode_01.mp3 --language en
```

### 场景 3: 讲座笔记
```bash
/transcribe lecture.mp4 --language zh --name "AI技术讲座"
```

### 场景 4: 采访记录
```bash
/transcribe interview.wav --name "用户访谈_张三"
```

## 🔍 查看转录结果

转录完成后，在 Obsidian 中：

1. 打开 `录音转文字/` 目录
2. 找到最新创建的笔记（按时间戳排序）
3. 查看完整的转录内容和时间轴

## ⚡ 性能说明

- **M4 芯片**: 优化的 CPU 性能，转录速度快
- **Large 模型**: 最佳准确度，适合重要内容
- **处理时间**: 取决于音频长度，通常几分钟内完成

## 🆘 故障排除

### 问题 1: 找不到 /transcribe 命令
**解决**: 确保 skill 文件已正确安装在 `~/.claude/skills/`

### 问题 2: 转录失败
**解决**:
- 检查音频文件是否存在
- 确认文件格式是否支持
- 查看错误信息

### 问题 3: Obsidian 中看不到笔记
**解决**:
- 刷新 Obsidian 文件列表
- 检查 `录音转文字/` 目录
- 确认 vault 路径正确

## 📞 获取帮助

```bash
# 查看帮助信息
/transcribe --help

# 或直接运行脚本查看帮助
python transcribe_obsidian.py --help
```

## 🎉 开始使用

现在您可以直接在 Claude Code 中使用：

```bash
/transcribe your_audio.mp3
```

转录结果会自动保存到您的 Obsidian vault！

---

**配置完成时间**: 2026-02-06
**Obsidian Vault**: kepano-obsidian-main
**转录目录**: 录音转文字/
