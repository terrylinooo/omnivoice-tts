# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Uno skill non ufficiale per Claude Code e Codex che esegue OmniVoice di k2-fsa in locale con [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Cosa fa

- Genera parlato offline in 646 lingue, incluso l'hokkien taiwanese.
- Usa una voce automatica, una voce progettata da attributi o il clone di una registrazione di riferimento che hai il diritto di usare.
- Supporta tag di pronuncia, conversione in cinese semplificato, batch JSON e più take. Vedi [testo e lingue](../references/text-and-languages.md).

## Articoli correlati

- Test del modello: [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning)
- Confronto delle voci integrate TTS: [Text to speech gratis: voci integrate di 12 modelli a confronto](https://terryl.in/it/blog/open-source-tts-builtin-voices)
- Confronto della clonazione vocale: [Voice cloning open source: 11 modelli TTS gratuiti a confronto](https://terryl.in/it/blog/open-source-tts-voice-cloning)

## Repo correlati

| Repo | Modello | Articolo di test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning) |

## Installazione

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

Puoi anche chiedere al tuo agente di installarlo.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

Per installarlo in un solo progetto, usa `.claude/skills/omnivoice-tts` o `.agents/skills/omnivoice-tts` dentro il progetto. Riavvia l'agente se lo skill non compare.

Richiede Linux x86-64 (Ubuntu su WSL2 per Windows) o macOS, Python 3.9+, `git`, `cmake` e un compilatore C++. Vulkan richiede gli header Vulkan e `glslc`. Installa `ffmpeg` per la conversione e la post-elaborazione dell'audio.

## Uso

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say Ho fatto il deploy del worker e poi ho controllato i log.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex (digita `$` o scegli lo skill con `/skills`)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say Ho fatto il deploy del worker e poi ho controllato i log.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### Oppure chiedilo a parole

```text
Leggi «Raise the anchor!» con la voce di un anziano con accento britannico, 3 versioni
Di' «Lí tsia̍h-pá buē?» in taiwanese con OmniVoice
Clona la mia voce da me.wav (dice «Hello, this is a test») e leggi questo paragrafo in francese
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Controlla sistema, strumenti e file installati |
| `setup` | Mostra il piano di installazione e attende la tua approvazione prima di installare |
| `say` | Legge con una voce determinata dal seed |
| `design` | Legge con una voce costruita da attributi |
| `clone` | Legge con la voce di una registrazione di riferimento |
| `codex-rule` | Stampa una regola per eseguire lo script fuori dalla sandbox di Codex e accedere alla GPU |

Ogni esecuzione scrive per impostazione predefinita in `./omnivoice-tts-output/<time>-<name>/`. I WAV originali restano in `raw/`, e `manifest.json` registra testo, impostazioni della voce o riferimento, seed, tempi e licenza. L'anteprima `index.html` elenca i take riusciti con il loro testo. Con ffmpeg, i take vengono rifilati, sfumati in uscita in 30 ms e normalizzati a -16 LUFS, in WAV e MP3 per impostazione predefinita e in OGG su richiesta.

## Hardware

Vulkan supporta la grafica integrata Intel e AMD e le GPU NVIDIA. CUDA richiede NVIDIA e il CUDA toolkit. Senza GPU si usa la CPU. Su macOS (Apple Silicon o Intel) audio.cpp usa Metal. Vedi [opzioni di installazione e velocità misurate](../references/hardware.md).

Se Codex segnala `GPU_NOT_VISIBLE`, segui i [passaggi per risolvere i problemi della GPU](../references/troubleshooting.md#gpu_not_visible).

## Cosa non può fare

- Controllare l'emozione o progettare voci da descrizioni libere. Vedi gli [attributi supportati](../references/voices.md#voice-design-attributes).
- Leggere l'hokkien taiwanese scritto in caratteri cinesi. Usa il Tâi-lô.
- Pronunciare correttamente ogni nome di prodotto. Vedi le [soluzioni per la pronuncia](../references/text-and-languages.md#english-product-names).

## Licenza

I pesi di OmniVoice sono **CC-BY-NC, solo per uso non commerciale**. Il setup scarica il modello a parte. [Model card su Hugging Face](https://huggingface.co/k2-fsa/OmniVoice)

Lo skill è distribuito con [licenza MIT](../LICENSE). Il codice di OmniVoice è Apache 2.0. Il tokenizer incluso ha una licenza separata. [Dettagli su licenze e attribuzione](../references/license.md)

## Altro dall'autore

[Strumenti di IA per lo sviluppo di videogiochi, in 15 lingue](https://terryl.in/it/blog)
