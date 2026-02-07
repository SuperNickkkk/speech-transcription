# ✅ Transcribe Skill 安装完成！

## 🎯 Skill 已正确安装

您的 `/transcribe` skill 现在已经正确配置在 Claude Code 中了！

### 📂 Skill 文件结构

```
~/.claude/skills/transcribe/
├── skill.json          # Skill 元数据
└── instructions.md     # Skill 执行指令
```

### 🚀 使用方法

现在您可以在 Claude Code 中直接使用 `/transcribe` 命令：

#### 基本用法
```
/transcribe audio.mp3
```

#### 指定语言
```
/transcribe audio.mp3 --language zh
/transcribe audio.mp3 --language en
```

#### 自定义笔记名称
```
/transcribe audio.mp3 --name "会议记录"
```

#### 使用不同模型
```
/transcribe audio.mp3 --model medium
```

### 📝 完整示例

```
# 转录中文会议录音
/transcribe 团队会议.mp3 --language zh --name "产品规划会议"

# 转录英文播客
/transcribe podcast.mp3 --language en

# 快速转录（使用 medium 模型）
/transcribe interview.mp3 --model medium --name "用户访谈"
```

### 🎯 工作流程

1. **调用 Skill**: 在 Claude Code 中输入 `/transcribe <audio_file>`
2. **自动处理**:
   - 加载 Whisper Large 模型
   - 转录音频内容
   - 生成 Markdown 格式笔记
3. **保存到 Obsidian**: 自动保存到 `录音转文字/` 目录
4. **完成**: 在 Obsidian 中查看转录结果

### 📍 保存位置

所有转录结果会自动保存到：
```
/Users/xiaoshengli/kepano-obsidian-main/录音转文字/
```

### 🎨 生成的笔记格式

每个笔记包含：
- ✅ Front Matter（元数据、标签、时间戳）
- ✅ 完整转录文本
- ✅ 详细时间轴（带时间戳的分段）
- ✅ 源文件信息
- ✅ Obsidian 标签：`#语音转录` `#音频笔记`

### 📁 支持的格式

**音频格式**:
- MP3, WAV, M4A, FLAC, OGG, WMA

**视频格式**（自动提取音频）:
- MP4, AVI, MKV

### 🌍 支持的语言

- 中文 (zh)
- 英文 (en)
- 日语 (ja)
- 韩语 (ko)
- 以及 95+ 其他语言
- 不指定时自动检测

### 🎛️ 可用模型

| 模型 | 准确度 | 速度 | 推荐场景 |
|------|--------|------|----------|
| large | 最佳 | 较慢 | **默认，推荐** |
| medium | 很好 | 中等 | 平衡选择 |
| small | 良好 | 快 | 快速处理 |
| base | 一般 | 很快 | 测试用 |

### 💡 使用技巧

1. **首次使用**: 模型已预加载，直接使用即可
2. **长音频**: M4 芯片处理速度快，无需担心
3. **批量处理**: 可以多次调用 skill 处理多个文件
4. **自定义名称**: 使用 `--name` 参数让笔记更有意义

### 🔍 查看结果

转录完成后：
1. 打开 Obsidian
2. 导航到 `录音转文字/` 目录
3. 找到最新的笔记（按时间戳排序）
4. 查看完整的转录内容和时间轴

### 🎉 立即开始

现在就试试吧！

```
/transcribe your_audio.mp3
```

转录结果会自动出现在您的 Obsidian vault 中！

---

**安装时间**: 2026-02-07
**Skill 位置**: `~/.claude/skills/transcribe/`
**Obsidian Vault**: `/Users/xiaoshengli/kepano-obsidian-main`
**转录目录**: `录音转文字/`
