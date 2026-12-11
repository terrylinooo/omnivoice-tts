# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Ein inoffizieller Claude-Code- und Codex-Skill, der OmniVoice von k2-fsa lokal mit [audio.cpp](https://github.com/0xShug0/audio.cpp) ausführt.

## Was er kann

- Erzeugt offline Sprache in 646 Sprachen, darunter Taiwanisches Hokkien.
- Nutzt eine automatische Stimme, eine aus Attributen entworfene Stimme oder den Klon einer Referenzaufnahme, die du verwenden darfst.
- Unterstützt Aussprache-Tags, Umwandlung in vereinfachtes Chinesisch, JSON-Batches und mehrere Takes. Siehe [Text und Sprachen](../references/text-and-languages.md).

## Verwandte Artikel

- Praxistest: [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning)
- Vergleich der integrierten TTS-Stimmen: [Gratis-TTS im Test: integrierte Stimmen bei 12 Modellen](https://terryl.in/de/blog/open-source-tts-builtin-voices)
- Vergleich des Voice Cloning: [Stimme klonen mit KI: 11 Open-Source-Modelle im Test](https://terryl.in/de/blog/open-source-tts-voice-cloning)

## Verwandte Repos

| Repo | Modell | Testartikel |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS kann per KI eine Stimme klonen](https://terryl.in/de/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning) |

## Installation

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

Du kannst die Installation auch deinem Agenten überlassen.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

Für eine Installation nur in einem Projekt nimm `.claude/skills/omnivoice-tts` oder `.agents/skills/omnivoice-tts` im Projekt. Starte den Agenten neu, falls der Skill nicht erscheint.

Benötigt Linux x86-64 (unter Windows Ubuntu in WSL2) oder macOS, Python 3.9+, `git`, `cmake` und einen C++-Compiler. Vulkan braucht die Vulkan-Header und `glslc`. Für Audiokonvertierung und Nachbearbeitung installiere `ffmpeg`.

## Verwendung

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say Ich habe den Worker deployt und dann die Logs geprüft.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex (`$` eingeben oder den Skill mit `/skills` auswählen)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say Ich habe den Worker deployt und dann die Logs geprüft.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### Oder sag es einfach

```text
Lies „Raise the anchor!“ mit der Stimme eines alten Mannes mit britischem Akzent, 3 Versionen
Sag „Lí tsia̍h-pá buē?“ auf Taiwanisch mit OmniVoice
Klone meine Stimme aus me.wav (darin steht „Hello, this is a test“) und lies diesen Absatz auf Französisch
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Prüft System, Tools und installierte Dateien |
| `setup` | Zeigt den Installationsplan und wartet vor der Installation auf deine Zustimmung |
| `say` | Liest mit einer durch den Seed bestimmten Stimme |
| `design` | Liest mit einer aus Attributen gebauten Stimme |
| `clone` | Liest mit der Stimme einer Referenzaufnahme |
| `codex-rule` | Gibt eine Regel aus, mit der das Skript für GPU-Zugriff außerhalb der Codex-Sandbox läuft |

Jeder Lauf schreibt standardmäßig nach `./omnivoice-tts-output/<time>-<name>/`. Die Original-WAVs bleiben in `raw/`, und `manifest.json` hält Text, Stimmeinstellungen oder Referenz, Seeds, Laufzeit und Lizenz fest. Die Vorschau `index.html` listet die erfolgreichen Takes mit ihrem Text. Mit ffmpeg werden Takes getrimmt, über 30 ms ausgeblendet und auf -16 LUFS normalisiert, standardmäßig als WAV und MP3, auf Wunsch auch als OGG.

## Hardware

Vulkan unterstützt integrierte Grafik von Intel und AMD sowie NVIDIA-GPUs. CUDA braucht eine NVIDIA-GPU und das CUDA Toolkit. Ohne GPU läuft es auf der CPU. Unter macOS (Apple Silicon oder Intel) läuft audio.cpp mit Metal. Siehe [Setup-Optionen und gemessene Geschwindigkeiten](../references/hardware.md).

Meldet Codex `GPU_NOT_VISIBLE`, folge den [Schritten zur GPU-Fehlerbehebung](../references/troubleshooting.md#gpu_not_visible).

## Was er nicht kann

- Emotionen steuern oder Stimmen aus freien Beschreibungen entwerfen. Siehe die [unterstützten Attribute](../references/voices.md#voice-design-attributes).
- Taiwanisches Hokkien aus chinesischen Schriftzeichen vorlesen. Verwende Tâi-lô.
- Jeden Produktnamen richtig aussprechen. Siehe [Workarounds für die Aussprache](../references/text-and-languages.md#english-product-names).

## Lizenz

Die OmniVoice-Gewichte stehen unter **CC-BY-NC, nur für nichtkommerzielle Nutzung**. Das Setup lädt das Modell separat herunter. [Modellkarte auf Hugging Face](https://huggingface.co/k2-fsa/OmniVoice)

Der Skill steht unter der [MIT-Lizenz](../LICENSE). Der OmniVoice-Code steht unter Apache 2.0. Der mitgelieferte Tokenizer hat eine eigene Lizenz. [Details zu Lizenz und Namensnennung](../references/license.md)

## Mehr vom Autor

[KI-Tools für die Spieleentwicklung, in 15 Sprachen](https://terryl.in/de/blog)
