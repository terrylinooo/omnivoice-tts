# omnivoice-tts

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 與 Codex skill，用 [audio.cpp](https://github.com/0xShug0/audio.cpp) 在本機執行 k2-fsa 的 OmniVoice。

## 功能

- 離線生成 646 種語言的語音，包含台語。
- 可用自動音色、依屬性設計的音色，或複製你有權使用的參考錄音。
- 支援發音標記、簡體中文轉換、JSON 批次和多版本輸出。詳見[文字與語言](../references/text-and-languages.md)。

## 相關文章

- 模型實測：[OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning)
- TTS 內建聲音比較：[免費文字轉語音推薦：12 款開源 TTS 內建聲音比較](https://terryl.in/zh-tw/blog/open-source-tts-builtin-voices)
- 聲音克隆比較：[AI 聲音克隆比較：11 款免費開源 TTS 模型實測](https://terryl.in/zh-tw/blog/open-source-tts-voice-cloning)

## 相關 repo

| Repo | 模型 | 實測文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 實測：智譜開源的中英文 AI 聲音克隆，可商用](https://terryl.in/zh-tw/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning) |

## 安裝

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

也可以直接請 agent 幫你安裝。

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

只想裝在單一專案，就放到專案裡的 `.claude/skills/omnivoice-tts` 或 `.agents/skills/omnivoice-tts`。skill 沒出現的話，重新啟動 agent。

需要 Linux x86-64（Windows 請用 WSL2 上的 Ubuntu）或 macOS、Python 3.9+、`git`、`cmake` 和 C++ 編譯器。Vulkan 需要 Vulkan 標頭檔和 `glslc`。音訊轉檔與後製需要安裝 `ffmpeg`。

## 使用方式

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say 我部署了 worker，然後檢查了 log。
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex（輸入 `$` 或用 `/skills` 選擇 skill）

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say 我部署了 worker，然後檢查了 log。
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### 或直接用說的

```text
用帶英國腔的老人聲音念「Raise the anchor!」，3 個版本
用 OmniVoice 以台語說「Lí tsia̍h-pá buē?」
用 me.wav 複製我的聲音（錄音內容是「Hello, this is a test」），用法文念這段
```

| 子指令 | 功能 |
|---|---|
| `doctor` | 檢查系統、工具和已安裝的檔案 |
| `setup` | 列出安裝計畫，等你同意後才安裝 |
| `say` | 用 seed 決定的音色朗讀 |
| `design` | 用屬性組成的音色朗讀 |
| `clone` | 用參考錄音的聲音朗讀 |
| `codex-rule` | 印出一條規則，讓腳本在 Codex 沙箱外執行以使用 GPU |

每次執行預設寫到 `./omnivoice-tts-output/<time>-<name>/`。原始 WAV 保留在 `raw/`，文字、音色設定或參考錄音、seed、耗時和授權都記在 `manifest.json`。`index.html` 預覽頁會列出成功的版本和對應文字。裝了 ffmpeg 時，每個版本會裁掉靜音、加 30 ms 淡出並正規化到 -16 LUFS，預設輸出 WAV 和 MP3，需要時也能輸出 OGG。

## 硬體

Vulkan 支援 Intel、AMD 內顯和 NVIDIA 顯示卡。CUDA 需要 NVIDIA 顯示卡和 CUDA toolkit。沒有 GPU 時改用 CPU。在 macOS（Apple Silicon 或 Intel）上，audio.cpp 使用 Metal 執行。詳見[安裝選項和實測速度](../references/hardware.md)。

Codex 回報 `GPU_NOT_VISIBLE` 時，請看 [GPU 疑難排解步驟](../references/troubleshooting.md#gpu_not_visible)。

## 做不到的事

- 控制情緒，或用自由描述設計音色。詳見[支援的屬性](../references/voices.md#voice-design-attributes)。
- 直接從漢字念出台語。請改用台羅拼音。
- 把每個產品名稱都念對。詳見[發音的替代寫法](../references/text-and-languages.md#english-product-names)。

## 授權

OmniVoice 權重採 **CC-BY-NC，僅限非商業使用**。模型會在 setup 時另外下載。[Hugging Face 模型頁](https://huggingface.co/k2-fsa/OmniVoice)

這個 skill 採 [MIT 授權](../LICENSE)。OmniVoice 程式碼採 Apache 2.0。內附的 tokenizer 另有授權。[授權與出處說明](../references/license.md)

## 作者的其他作品

[遊戲開發用的 AI 工具，提供 15 種語言](https://terryl.in/zh-tw/blog)
