# 测试 Obsidian 集成

## 快速测试

如果您有音频文件，可以立即测试：

```bash
# 方法 1: 使用 Claude Code Skill
/transcribe your_audio.mp3

# 方法 2: 直接运行脚本
cd /Users/xiaoshengli/PROJECTs/speech-transcription
source venv/bin/activate
python transcribe_obsidian.py your_audio.mp3
```

## 测试示例

假设您有一个名为 `test.mp3` 的音频文件：

```bash
# 基本转录
/transcribe test.mp3

# 指定中文
/transcribe test.mp3 --language zh

# 自定义名称
/transcribe test.mp3 --name "测试转录"
```

## 验证结果

转录完成后：

1. 打开 Obsidian
2. 导航到 `录音转文字/` 目录
3. 查看新创建的 Markdown 笔记
4. 笔记包含：
   - 完整转录文本
   - 时间戳
   - 详细时间轴
   - 元数据

## 文件位置

- **Obsidian Vault**: `/Users/xiaoshengli/kepano-obsidian-main`
- **转录目录**: `录音转文字/`
- **Skill 配置**: `~/.claude/skills/transcribe.yaml`
- **Skill 脚本**: `~/.claude/skills/transcribe.sh`
- **转录脚本**: `/Users/xiaoshengli/PROJECTs/speech-transcription/transcribe_obsidian.py`

## 下一步

准备好后，只需在 Claude Code 中输入：

```
/transcribe your_audio_file.mp3
```

就可以开始使用了！
