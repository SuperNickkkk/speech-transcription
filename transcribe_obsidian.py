#!/usr/bin/env python3
"""
Obsidian 语音转录工具
自动将音频文件转录并保存到 Obsidian vault
"""

import argparse
import sys
import os
from pathlib import Path
from datetime import datetime
import whisper
import torch

# Obsidian vault 配置
OBSIDIAN_VAULT = "/Users/xiaoshengli/kepano-obsidian-main"
TRANSCRIPTION_DIR = "录音转文字"

# 项目配置
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config


def get_device():
    """检测并返回最佳可用设备"""
    if torch.cuda.is_available():
        device = "cuda"
        gpu_name = torch.cuda.get_device_name(0)
        print(f"✓ NVIDIA GPU detected: {gpu_name}")
    elif torch.backends.mps.is_available():
        device = "cpu"
        print("✓ Apple Silicon detected - using optimized CPU")
    else:
        device = "cpu"
        print("✓ Using CPU")
    return device


def check_file_exists(file_path):
    """检查音频文件是否存在"""
    if not os.path.exists(file_path):
        print(f"❌ 错误: 文件不存在: {file_path}")
        sys.exit(1)
    return True


def load_model(model_name, device):
    """加载 Whisper 模型"""
    print(f"\n📥 加载 Whisper 模型: {model_name}")
    try:
        model = whisper.load_model(model_name, device=device)
        print(f"✓ 模型加载成功")
        return model
    except Exception as e:
        print(f"❌ 模型加载失败: {e}")
        sys.exit(1)


def transcribe_audio(model, audio_file, language=None):
    """转录音频文件"""
    print(f"\n🎙️  开始转录: {audio_file}")

    try:
        options = {
            "language": language,
            "verbose": False,
            "fp16": config.ENABLE_FP16 and torch.cuda.is_available()
        }
        options = {k: v for k, v in options.items() if v is not None}

        result = model.transcribe(audio_file, **options)
        return result
    except Exception as e:
        print(f"❌ 转录失败: {e}")
        sys.exit(1)


def create_obsidian_note(result, audio_file, output_path, language):
    """创建 Obsidian 格式的笔记"""
    audio_name = Path(audio_file).stem
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    detected_lang = result.get("language", language or "auto")

    # 创建 Obsidian 友好的 Markdown 格式
    content = f"""---
created: {timestamp}
tags: [语音转录, 音频笔记]
source: {Path(audio_file).name}
language: {detected_lang}
---

# {audio_name}

## 📝 转录内容

{result['text'].strip()}

## 📊 元数据

- **原始文件**: `{Path(audio_file).name}`
- **转录时间**: {timestamp}
- **检测语言**: {detected_lang}
- **转录模型**: Whisper Large

## 🎯 详细时间轴

"""

    # 添加带时间戳的段落
    if "segments" in result:
        for segment in result["segments"]:
            start_time = format_timestamp(segment["start"])
            end_time = format_timestamp(segment["end"])
            text = segment["text"].strip()
            content += f"\n**[{start_time} - {end_time}]**\n{text}\n"

    content += f"\n---\n\n*由 Whisper AI 自动转录*\n"

    # 保存到 Obsidian vault
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"\n✅ 转录完成！")
        print(f"📄 已保存到: {output_path}")
        return True
    except Exception as e:
        print(f"❌ 保存失败: {e}")
        return False


def format_timestamp(seconds):
    """格式化时间戳"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)

    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    else:
        return f"{minutes:02d}:{secs:02d}"


def main():
    parser = argparse.ArgumentParser(
        description="将音频文件转录并保存到 Obsidian vault",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python transcribe_obsidian.py audio.mp3
  python transcribe_obsidian.py audio.mp3 --language zh
  python transcribe_obsidian.py audio.mp3 --model medium
  python transcribe_obsidian.py audio.mp3 --name "会议记录"
        """
    )

    parser.add_argument("audio_file", help="音频文件路径")
    parser.add_argument("--model", default=config.DEFAULT_MODEL,
                       choices=config.AVAILABLE_MODELS,
                       help=f"模型大小 (默认: {config.DEFAULT_MODEL})")
    parser.add_argument("--language", default=None,
                       help="语言代码 (例如: zh, en)，不指定则自动检测")
    parser.add_argument("--name", default=None,
                       help="自定义笔记名称")

    args = parser.parse_args()

    # 验证输入文件
    check_file_exists(args.audio_file)

    # 确定输出文件名
    if args.name:
        note_name = args.name
    else:
        note_name = Path(args.audio_file).stem

    # 添加时间戳避免重名
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_filename = f"{note_name}_{timestamp}.md"

    # 创建完整输出路径
    output_dir = Path(OBSIDIAN_VAULT) / TRANSCRIPTION_DIR
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / output_filename

    print("="*60)
    print("🎙️  Obsidian 语音转录工具")
    print("="*60)
    print(f"📁 Obsidian Vault: {OBSIDIAN_VAULT}")
    print(f"📂 保存目录: {TRANSCRIPTION_DIR}")
    print(f"📄 输出文件: {output_filename}")
    print("="*60)

    # 获取设备并加载模型
    device = get_device()
    model = load_model(args.model, device)

    # 转录音频
    result = transcribe_audio(model, args.audio_file, args.language)

    # 显示转录结果
    print("\n" + "="*60)
    print("📝 转录结果预览:")
    print("="*60)
    preview = result["text"][:200] + "..." if len(result["text"]) > 200 else result["text"]
    print(preview)
    print("="*60)

    # 创建 Obsidian 笔记
    success = create_obsidian_note(result, args.audio_file, output_path, args.language)

    if success:
        print(f"\n🎉 成功！您可以在 Obsidian 中打开笔记:")
        print(f"   {TRANSCRIPTION_DIR}/{output_filename}")

        # 显示检测到的语言
        if args.language is None and "language" in result:
            detected_lang = result["language"]
            print(f"\n🌍 检测到的语言: {detected_lang}")

    print("\n✨ 转录完成！")


if __name__ == "__main__":
    main()
