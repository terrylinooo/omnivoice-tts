# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Неофициальный skill для Claude Code и Codex, который запускает OmniVoice от k2-fsa локально через [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Что он делает

- Синтезирует речь офлайн на 646 языках, включая тайваньский хокло.
- Использует автоматический голос, голос, собранный из атрибутов, или клон эталонной записи, которую вы вправе использовать.
- Поддерживает теги произношения, преобразование в упрощённый китайский, пакеты JSON и несколько дублей. См. [текст и языки](../references/text-and-languages.md).

## Статьи по теме

- Тест модели: [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning)
- Сравнение встроенных голосов TTS: [Озвучка текста нейросетью: тест встроенных голосов 12 моделей](https://terryl.in/ru/blog/open-source-tts-builtin-voices)
- Сравнение клонирования голоса: [Клонирование голоса: сравнил 11 моделей TTS с открытым кодом](https://terryl.in/ru/blog/open-source-tts-voice-cloning)

## Связанные репозитории

| Репозиторий | Модель | Статья с тестом |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: клонирование голоса на китайском и английском](https://terryl.in/ru/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning) |

## Установка

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

Можно также попросить агента установить его.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

Для установки в один проект используйте `.claude/skills/omnivoice-tts` или `.agents/skills/omnivoice-tts` внутри проекта. Если skill не появился, перезапустите агента.

Нужны Linux x86-64 (в Windows — Ubuntu в WSL2) или macOS, Python 3.9+, `git`, `cmake` и компилятор C++. Для Vulkan нужны заголовки Vulkan и `glslc`. Для конвертации и обработки аудио установите `ffmpeg`.

## Использование

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say Я задеплоил worker, а потом проверил логи.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex (введите `$` или выберите skill через `/skills`)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say Я задеплоил worker, а потом проверил логи.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### Или просто скажите

```text
Прочитай «Raise the anchor!» голосом старика с британским акцентом, 3 версии
Скажи «Lí tsia̍h-pá buē?» на тайваньском через OmniVoice
Клонируй мой голос из me.wav (там сказано «Hello, this is a test») и прочитай этот абзац по-французски
```

| Подкоманда | Что делает |
|---|---|
| `doctor` | Проверяет систему, инструменты и установленные файлы |
| `setup` | Показывает план установки и ждёт подтверждения перед установкой |
| `say` | Читает голосом, который задаётся seed |
| `design` | Читает голосом, собранным из атрибутов |
| `clone` | Читает голосом эталонной записи |
| `codex-rule` | Выводит правило для запуска скрипта вне песочницы Codex, чтобы получить доступ к GPU |

По умолчанию каждый запуск пишет в `./omnivoice-tts-output/<time>-<name>/`. Исходные WAV остаются в `raw/`, а `manifest.json` хранит текст, настройки голоса или эталон, seed, время и лицензию. Превью `index.html` показывает удачные дубли с текстом. Если есть ffmpeg, дубли обрезаются, получают затухание 30 мс и нормализуются до -16 LUFS; по умолчанию сохраняются WAV и MP3, по запросу — OGG.

## Оборудование

Vulkan поддерживает встроенную графику Intel и AMD и видеокарты NVIDIA. Для CUDA нужны NVIDIA и CUDA toolkit. Без GPU используется CPU. На macOS (Apple Silicon или Intel) audio.cpp работает через Metal. См. [варианты установки и замеры скорости](../references/hardware.md).

Если Codex сообщает `GPU_NOT_VISIBLE`, см. [шаги по устранению проблем с GPU](../references/troubleshooting.md#gpu_not_visible).

## Чего он не умеет

- Управлять эмоциями или создавать голос по свободному описанию. См. [поддерживаемые атрибуты](../references/voices.md#voice-design-attributes).
- Читать тайваньский хокло, записанный иероглифами. Используйте Tâi-lô.
- Правильно произносить все названия продуктов. См. [обходные пути для произношения](../references/text-and-languages.md#english-product-names).

## Лицензия

Веса OmniVoice распространяются по **CC-BY-NC, только для некоммерческого использования**. Setup скачивает модель отдельно. [Карточка модели на Hugging Face](https://huggingface.co/k2-fsa/OmniVoice)

Skill распространяется по [лицензии MIT](../LICENSE). Код OmniVoice — Apache 2.0. У встроенного tokenizer своя лицензия. [Подробнее о лицензиях и атрибуции](../references/license.md)

## Ещё от автора

[ИИ-инструменты для разработки игр, на 15 языках](https://terryl.in/ru/blog)
