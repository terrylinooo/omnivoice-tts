# omnivoice-tts

**English** · [繁體中文](readmes/README.zh-TW.md) · [简体中文](readmes/README.zh-CN.md) · [日本語](readmes/README.ja.md) · [한국어](readmes/README.ko.md) · [Français](readmes/README.fr.md) · [Deutsch](readmes/README.de.md) · [Español](readmes/README.es.md) · [Português](readmes/README.pt-BR.md) · [Italiano](readmes/README.it.md) · [Русский](readmes/README.ru.md) · [Türkçe](readmes/README.tr.md) · [العربية](readmes/README.ar.md) · [Tiếng Việt](readmes/README.vi.md) · [Bahasa Indonesia](readmes/README.id.md)

An unofficial Claude Code and Codex skill for running k2-fsa's OmniVoice locally with [audio.cpp](https://github.com/0xShug0/audio.cpp).

## What it does

- Generates offline speech in 646 languages, including Taiwanese Hokkien.
- Uses an automatic voice, a voice designed from attributes, or a clone of a reference recording you have the right to use.
- Supports pronunciation tags, Simplified Chinese conversion, JSON batches and multiple takes. See [text and languages](references/text-and-languages.md).

## Hands-on tests

- Hands-on test: [OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning)
- TTS built-in voice comparison: [Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
- Voice cloning comparison: [AI Voice Cloning: I Tested 11 Free, Open Source TTS Models](https://terryl.in/en/blog/open-source-tts-voice-cloning)

## Install

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

You can also ask your agent to install it.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

For a project install, use `.claude/skills/omnivoice-tts` or `.agents/skills/omnivoice-tts` inside the project. Restart the agent if the skill does not appear.

Requires Linux x86-64 (Ubuntu on WSL2 for Windows) or macOS, Python 3.9+, `git`, `cmake` and a C++ compiler. Vulkan needs Vulkan headers and `glslc`. Install `ffmpeg` for audio conversion and post-processing.

## Use

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say I deployed the worker, then checked the logs.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex (type `$` or pick the skill with `/skills`)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say I deployed the worker, then checked the logs.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### Or just say it

```text
Read "Raise the anchor!" in an old man's voice with a British accent, 3 versions
Say "Lí tsia̍h-pá buē?" in Taiwanese with OmniVoice
Clone my voice from me.wav (it says "Hello, this is a test") and read this paragraph in French
```

| Subcommand | What it does |
|---|---|
| `doctor` | Checks the system, tools and installed files |
| `setup` | Shows the install plan and waits for approval before installation |
| `say` | Reads with a voice determined by the seed |
| `design` | Reads with a voice built from attributes |
| `clone` | Reads in the voice of a reference recording |
| `codex-rule` | Prints a rule to run the script outside the Codex sandbox for GPU access |

Each run writes to `./omnivoice-tts-output/<time>-<name>/` by default. It keeps original WAVs in `raw/` and records text, voice settings or reference, seeds, timing and license in `manifest.json`. The `index.html` preview lists successful takes with their text. With ffmpeg, takes are trimmed, faded out over 30 ms and normalized to -16 LUFS, with WAV and MP3 by default and OGG on request.

## Hardware

Vulkan supports Intel and AMD integrated graphics and NVIDIA GPUs. CUDA requires NVIDIA and the CUDA toolkit. CPU is the fallback. On macOS (Apple Silicon or Intel), audio.cpp runs on Metal. See [setup options and measured speeds](references/hardware.md).

If Codex reports `GPU_NOT_VISIBLE`, see the [GPU troubleshooting steps](references/troubleshooting.md#gpu_not_visible).

## What it cannot do

- Control emotion or design voices from free-form descriptions. See the [supported attributes](references/voices.md#voice-design-attributes).
- Read Taiwanese Hokkien from Chinese characters. Use Tai-lo.
- Read every product name correctly. See [pronunciation workarounds](references/text-and-languages.md#english-product-names).

## Related repos

| Repo | Model | Test article |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning) |

## License

OmniVoice weights are **CC-BY-NC, non-commercial use only**. Setup downloads the model separately. [Hugging Face model card](https://huggingface.co/k2-fsa/OmniVoice)

The skill is [MIT licensed](LICENSE). OmniVoice code is Apache 2.0. The bundled tokenizer has a separate license. [License and attribution details](references/license.md)

## More from the author

[AI tools for game development, in 15 languages](https://terryl.in/en/blog)
