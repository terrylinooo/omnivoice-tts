# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 和 Codex skill，用 [audio.cpp](https://github.com/0xShug0/audio.cpp) 在本地运行 k2-fsa 的 OmniVoice。

## 功能

- 离线生成 646 种语言的语音，包括台湾闽南语。
- 可以用自动音色、按属性设计的音色，或克隆你有权使用的参考录音。
- 支持发音标记、简体中文转换、JSON 批处理和多版本输出。详见[文本与语言](../references/text-and-languages.md)。

## 相关文章

- 模型实测：[OmniVoice 实测：支持 646 种语言的声音克隆，非商用 TTS](https://terryl.in/zh-cn/blog/omnivoice-voice-cloning)
- TTS 内置声音比较：[免费文字转语音：12 款开源 TTS 内置音色对比](https://terryl.in/zh-cn/blog/open-source-tts-builtin-voices)
- 声音克隆比较：[AI 声音克隆实测：11 款开源 TTS 的声音相似度和错字率](https://terryl.in/zh-cn/blog/open-source-tts-voice-cloning)

## 相关 repo

| Repo | 模型 | 实测文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 实测：3 GB 的免费 AI 声音克隆，中英夹杂也念得好](https://terryl.in/zh-cn/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免费 AI 配音，可商用：Kokoro TTS 为游戏角色配音](https://terryl.in/zh-cn/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 实测：免费可商用的 AI声音克隆](https://terryl.in/zh-cn/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 实测：中英夹杂声音克隆，没有独显也能跑](https://terryl.in/zh-cn/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教程：免费开源 AI 声音克隆，CPU 也能跑](https://terryl.in/zh-cn/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教程：免费 AI 声音克隆，Intel 核显一句约 8 秒](https://terryl.in/zh-cn/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 实测：免费 AI 声音克隆，笔记本 CPU 也能跑](https://terryl.in/zh-cn/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 实测：智谱开源 AI声音克隆，免费可商用](https://terryl.in/zh-cn/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 实测：B 站开源 AI 声音克隆，免费可商用](https://terryl.in/zh-cn/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [OmniVoice 实测：支持 646 种语言的声音克隆，非商用 TTS](https://terryl.in/zh-cn/blog/omnivoice-voice-cloning) |

## 安装

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

也可以直接让 agent 帮你安装。

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

只装在单个项目里的话，放到项目中的 `.claude/skills/omnivoice-tts` 或 `.agents/skills/omnivoice-tts`。skill 没出现就重启 agent。

需要 Linux x86-64（Windows 用 WSL2 上的 Ubuntu）或 macOS、Python 3.9+、`git`、`cmake` 和 C++ 编译器。Vulkan 需要 Vulkan 头文件和 `glslc`。音频转换和后期处理需要安装 `ffmpeg`。

## 用法

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say 我部署了 worker，然后查看了日志。
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex（输入 `$` 或用 `/skills` 选择 skill）

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say 我部署了 worker，然后查看了日志。
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### 或者直接说

```text
用带英国口音的老人声音读“Raise the anchor!”，3 个版本
用 OmniVoice 以台湾闽南语说“Lí tsia̍h-pá buē?”
用 me.wav 克隆我的声音（录音内容是“Hello, this is a test”），用法语读这段话
```

| 子命令 | 功能 |
|---|---|
| `doctor` | 检查系统、工具和已安装的文件 |
| `setup` | 列出安装计划，等你同意后再安装 |
| `say` | 用 seed 决定的音色朗读 |
| `design` | 用属性组合出的音色朗读 |
| `clone` | 用参考录音的声音朗读 |
| `codex-rule` | 输出一条规则，让脚本在 Codex 沙箱外运行以使用 GPU |

每次运行默认写入 `./omnivoice-tts-output/<time>-<name>/`。原始 WAV 保存在 `raw/`，文本、音色设置或参考录音、seed、耗时和许可证都记录在 `manifest.json`。`index.html` 预览页列出成功的版本及对应文本。装有 ffmpeg 时，会裁掉静音、加 30 ms 淡出并归一化到 -16 LUFS，默认输出 WAV 和 MP3，需要时也可输出 OGG。

## 硬件

Vulkan 支持 Intel、AMD 集成显卡和 NVIDIA 显卡。CUDA 需要 NVIDIA 显卡和 CUDA toolkit。没有 GPU 时使用 CPU。在 macOS（Apple Silicon 或 Intel）上，audio.cpp 使用 Metal 运行。详见[安装选项和实测速度](../references/hardware.md)。

如果 Codex 报告 `GPU_NOT_VISIBLE`，请参阅 [GPU 故障排除步骤](../references/troubleshooting.md#gpu_not_visible)。

## 做不到的事

- 控制情绪，或用自由描述设计音色。详见[支持的属性](../references/voices.md#voice-design-attributes)。
- 直接从汉字读出台湾闽南语。请改用台罗拼音。
- 把每个产品名都读对。详见[发音的变通写法](../references/text-and-languages.md#english-product-names)。

## 许可证

OmniVoice 权重采用 **CC-BY-NC，仅限非商业用途**。模型在 setup 时单独下载。[Hugging Face 模型卡](https://huggingface.co/k2-fsa/OmniVoice)

本 skill 采用 [MIT 许可证](../LICENSE)。OmniVoice 代码采用 Apache 2.0。附带的 tokenizer 另有许可证。[许可证与署名说明](../references/license.md)

## 作者的更多作品

[游戏开发 AI 工具，提供 15 种语言](https://terryl.in/zh-cn/blog)
