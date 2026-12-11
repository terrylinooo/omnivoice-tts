# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill no oficial para Claude Code y Codex que ejecuta OmniVoice de k2-fsa en local con [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Qué hace

- Genera voz sin conexión en 646 idiomas, incluido el hokkien taiwanés.
- Usa una voz automática, una voz diseñada a partir de atributos o un clon de una grabación de referencia que tengas derecho a usar.
- Admite etiquetas de pronunciación, conversión a chino simplificado, lotes JSON y varias tomas. Consulta [texto e idiomas](../references/text-and-languages.md).

## Artículos relacionados

- Prueba del modelo: [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning)
- Comparativa de voces integradas TTS: [Voces integradas a prueba: 12 modelos de texto a voz gratis](https://terryl.in/es/blog/open-source-tts-builtin-voices)
- Comparativa de clonación de voz: [Clonar voz con IA: puse a prueba 11 modelos de código abierto](https://terryl.in/es/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artículo de prueba |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS permite clonar voz con IA en dos idiomas](https://terryl.in/es/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning) |

## Instalación

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

También puedes pedirle a tu agente que lo instale.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

Para instalarlo solo en un proyecto, usa `.claude/skills/omnivoice-tts` o `.agents/skills/omnivoice-tts` dentro del proyecto. Reinicia el agente si el skill no aparece.

Requiere Linux x86-64 (Ubuntu en WSL2 para Windows) o macOS, Python 3.9+, `git`, `cmake` y un compilador de C++. Vulkan necesita los encabezados de Vulkan y `glslc`. Instala `ffmpeg` para la conversión y el posprocesado de audio.

## Uso

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say Desplegué el worker y luego revisé los logs.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex (escribe `$` o elige el skill con `/skills`)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say Desplegué el worker y luego revisé los logs.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### O simplemente pídelo

```text
Lee «Raise the anchor!» con voz de anciano y acento británico, 3 versiones
Di «Lí tsia̍h-pá buē?» en taiwanés con OmniVoice
Clona mi voz a partir de me.wav (dice «Hello, this is a test») y lee este párrafo en francés
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Revisa el sistema, las herramientas y los archivos instalados |
| `setup` | Muestra el plan de instalación y espera tu aprobación antes de instalar |
| `say` | Lee con una voz determinada por el seed |
| `design` | Lee con una voz creada a partir de atributos |
| `clone` | Lee con la voz de una grabación de referencia |
| `codex-rule` | Imprime una regla para ejecutar el script fuera del sandbox de Codex y acceder a la GPU |

Cada ejecución escribe por defecto en `./omnivoice-tts-output/<time>-<name>/`. Los WAV originales se guardan en `raw/`, y `manifest.json` registra el texto, los ajustes de voz o la referencia, los seeds, el tiempo y la licencia. La vista previa `index.html` lista las tomas correctas con su texto. Con ffmpeg, las tomas se recortan, se les aplica un fundido de salida de 30 ms y se normalizan a -16 LUFS, en WAV y MP3 por defecto y en OGG si lo pides.

## Hardware

Vulkan es compatible con gráficos integrados Intel y AMD y con GPU NVIDIA. CUDA requiere NVIDIA y el CUDA toolkit. Sin GPU, se usa la CPU. En macOS (Apple Silicon o Intel), audio.cpp usa Metal. Consulta las [opciones de instalación y velocidades medidas](../references/hardware.md).

Si Codex informa `GPU_NOT_VISIBLE`, consulta los [pasos para solucionar problemas de GPU](../references/troubleshooting.md#gpu_not_visible).

## Qué no puede hacer

- Controlar la emoción ni diseñar voces a partir de descripciones libres. Consulta los [atributos admitidos](../references/voices.md#voice-design-attributes).
- Leer hokkien taiwanés escrito en caracteres chinos. Usa Tâi-lô.
- Pronunciar bien todos los nombres de productos. Consulta las [soluciones de pronunciación](../references/text-and-languages.md#english-product-names).

## Licencia

Los pesos de OmniVoice son **CC-BY-NC, solo para uso no comercial**. El setup descarga el modelo por separado. [Ficha del modelo en Hugging Face](https://huggingface.co/k2-fsa/OmniVoice)

El skill tiene [licencia MIT](../LICENSE). El código de OmniVoice es Apache 2.0. El tokenizer incluido tiene una licencia aparte. [Detalles de licencia y atribución](../references/license.md)

## Más del autor

[Herramientas de IA para desarrollo de videojuegos, en 15 idiomas](https://terryl.in/es/blog)
