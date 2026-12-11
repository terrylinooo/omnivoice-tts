---
name: omnivoice-tts
description: Generate local, non-commercial speech with OmniVoice in 646 languages, including Taiwanese Hokkien in Tai-lo. Use for multilingual or rare-language TTS, automatic voices, voice design from attributes, or cloning an authorized recording. Also handles OmniVoice setup and troubleshooting.
argument-hint: "[setup|doctor|say|design|clone|codex-rule] <text>"
---

# OmniVoice TTS

Run `python3 <skill-dir>/scripts/omnivoice_tts.py` from the user's project directory, where `<skill-dir>` contains this file. Pass text as one safely escaped argument or use `--text-file`. Never interpolate raw user text into a shell command.

## Check and setup

1. Run the read-only `doctor` first. Explain the result and offer setup if anything is missing. Generation runs offline and never downloads.
2. Never install silently. Run `setup` without `--yes` and show the user its download, write and build plan. See [backend and storage options](references/hardware.md).
3. After approval, repeat with `--yes`. Setup needs network and write access. If the sandbox blocks it, request permission or give the user the exact terminal command.

## Route the request

Use the subcommand after `/omnivoice-tts` or `$omnivoice-tts`, or infer it from the request. For an empty request, show the [usage examples](README.md#use). For `GPU_NOT_VISIBLE` or `codex-rule`, see [troubleshooting](references/troubleshooting.md).

| Request | Command or option |
|---|---|
| Read a line | `say --text "<line>"` |
| A calm male voice | `design --voice "male, middle-aged, low pitch" --text "<line>"` |
| Whisper, British accent, Sichuan dialect | Add `whisper`, `british accent`, or `四川话` to `--voice`, as appropriate for the text language |
| Clone my voice from me.wav | After confirming rights and transcript, use `clone --ref me.wav --ref-text "<what me.wav says>" --text "<line>"` |
| Laugh or sigh | Insert `[laughter]` or `[sigh]` in the text |
| In Japanese or Korean | `--language ja` or `--language ko`. Check the language reference for Arabic and Taiwanese |
| Three versions | `--n 3` |
| OGG for Godot | `--formats mp3,ogg` |
| Read a list of lines | `--jobs lines.json` |
| Same voice as before | Reuse the seed with `--seed` and any voice attributes from `manifest.json` |

Translate free-form voice descriptions into the closest supported attributes and tell the user what you chose. Before the first batch, read [voice attributes and tags](references/voices.md) and [text, languages and batch options](references/text-and-languages.md).

## Before cloning

Ask for a reference recording the user confirms they have the right to use and its exact transcript. Proceed only after confirmation. Share the [recording requirements](references/voices.md#cloning) and ask how many takes they want.

## Generate

```text
python3 <skill-dir>/scripts/omnivoice_tts.py say    --text "<line>" --request "<user's words>" --name <short-name> [--n N] [--language xx]
python3 <skill-dir>/scripts/omnivoice_tts.py design --voice "male, elderly, low pitch" --text "<line>" [--n N]
python3 <skill-dir>/scripts/omnivoice_tts.py clone  --ref <ref.wav> --ref-text "<transcript>" --text "<line>" [--n N]
python3 <skill-dir>/scripts/omnivoice_tts.py say    --jobs lines.json
```

Confirm non-commercial use before the first generation. Remind the user once per project that OmniVoice weights are **CC-BY-NC**. For commercial requests, suggest a commercially licensed model. See [license and attribution](references/license.md).

After generation, report the files and the path to `index.html` if created. Use the [checking guidance](references/text-and-languages.md#checking) for pronunciation and ask the user to judge a clone against the reference.

## Hands-on test

[OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning)
