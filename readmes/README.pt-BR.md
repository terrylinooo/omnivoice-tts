# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Um skill não oficial para Claude Code e Codex que roda o OmniVoice da k2-fsa localmente com [audio.cpp](https://github.com/0xShug0/audio.cpp).

## O que ele faz

- Gera fala offline em 646 idiomas, incluindo o hokkien taiwanês.
- Usa uma voz automática, uma voz criada a partir de atributos ou um clone de uma gravação de referência que você tenha direito de usar.
- Suporta tags de pronúncia, conversão para chinês simplificado, lotes em JSON e várias tomadas. Veja [texto e idiomas](../references/text-and-languages.md).

## Artigos relacionados

- Teste do modelo: [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning)
- Comparativo de vozes integradas TTS: [Texto em voz grátis: 12 modelos, com foco nas vozes integradas](https://terryl.in/pt/blog/open-source-tts-builtin-voices)
- Comparativo de clonagem de voz: [Testei 11 modelos open source para clonar voz com IA](https://terryl.in/pt/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artigo de teste |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS para clonar voz com IA em chinês e inglês](https://terryl.in/pt/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning) |

## Instalação

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

Você também pode pedir ao seu agente para instalar.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

Para instalar só em um projeto, use `.claude/skills/omnivoice-tts` ou `.agents/skills/omnivoice-tts` dentro do projeto. Reinicie o agente se o skill não aparecer.

Requer Linux x86-64 (Ubuntu no WSL2 para Windows) ou macOS, Python 3.9+, `git`, `cmake` e um compilador C++. O Vulkan precisa dos headers do Vulkan e do `glslc`. Instale o `ffmpeg` para conversão e pós-processamento de áudio.

## Uso

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say Fiz o deploy do worker e depois conferi os logs.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex (digite `$` ou escolha o skill com `/skills`)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say Fiz o deploy do worker e depois conferi os logs.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### Ou só peça

```text
Leia "Raise the anchor!" com voz de homem idoso e sotaque britânico, 3 versões
Diga "Lí tsia̍h-pá buē?" em taiwanês com o OmniVoice
Clone minha voz a partir de me.wav (ela diz "Hello, this is a test") e leia este parágrafo em francês
```

| Subcomando | O que faz |
|---|---|
| `doctor` | Verifica o sistema, as ferramentas e os arquivos instalados |
| `setup` | Mostra o plano de instalação e espera sua aprovação antes de instalar |
| `say` | Lê com uma voz definida pelo seed |
| `design` | Lê com uma voz montada a partir de atributos |
| `clone` | Lê com a voz de uma gravação de referência |
| `codex-rule` | Imprime uma regra para rodar o script fora do sandbox do Codex e acessar a GPU |

Cada execução grava por padrão em `./omnivoice-tts-output/<time>-<name>/`. Os WAVs originais ficam em `raw/`, e o `manifest.json` registra o texto, as configurações de voz ou a referência, os seeds, o tempo e a licença. A prévia `index.html` lista as tomadas bem-sucedidas com o texto. Com ffmpeg, as tomadas são cortadas, recebem fade-out de 30 ms e são normalizadas para -16 LUFS, em WAV e MP3 por padrão e em OGG sob pedido.

## Hardware

O Vulkan suporta gráficos integrados Intel e AMD e GPUs NVIDIA. O CUDA exige NVIDIA e o CUDA toolkit. Sem GPU, roda na CPU. No macOS (Apple Silicon ou Intel), o audio.cpp usa Metal. Veja as [opções de instalação e velocidades medidas](../references/hardware.md).

Se o Codex informar `GPU_NOT_VISIBLE`, veja os [passos para resolver problemas de GPU](../references/troubleshooting.md#gpu_not_visible).

## O que ele não faz

- Controlar emoção ou criar vozes a partir de descrições livres. Veja os [atributos suportados](../references/voices.md#voice-design-attributes).
- Ler hokkien taiwanês escrito em caracteres chineses. Use Tâi-lô.
- Pronunciar corretamente todo nome de produto. Veja as [alternativas de pronúncia](../references/text-and-languages.md#english-product-names).

## Licença

Os pesos do OmniVoice são **CC-BY-NC, apenas para uso não comercial**. O setup baixa o modelo separadamente. [Model card no Hugging Face](https://huggingface.co/k2-fsa/OmniVoice)

O skill tem [licença MIT](../LICENSE). O código do OmniVoice é Apache 2.0. O tokenizer incluído tem uma licença própria. [Detalhes de licença e atribuição](../references/license.md)

## Mais do autor

[Ferramentas de IA para desenvolvimento de jogos, em 15 idiomas](https://terryl.in/pt/blog)
