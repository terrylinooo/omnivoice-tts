# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

k2-fsa의 OmniVoice를 [audio.cpp](https://github.com/0xShug0/audio.cpp)로 로컬에서 실행하는 비공식 Claude Code·Codex skill입니다.

## 기능

- 대만어(대만 민남어)를 포함한 646개 언어의 음성을 오프라인으로 생성합니다.
- 자동 음성, 속성으로 설계한 음성, 또는 사용 권한이 있는 참조 녹음의 클론을 사용합니다.
- 발음 태그, 간체 중국어 변환, JSON 일괄 처리, 여러 테이크를 지원합니다. [텍스트와 언어](../references/text-and-languages.md)를 참고하세요.

## 관련 글

- 모델 실측: [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning)
- TTS 내장 음성 비교: [무료 TTS 12종 비교: 오픈소스 모델의 내장 음성](https://terryl.in/ko/blog/open-source-tts-builtin-voices)
- 음성 클론 비교: [오픈소스 TTS 11종으로 보이스 클로닝 테스트: AI 목소리 복제 비교](https://terryl.in/ko/blog/open-source-tts-voice-cloning)

## 관련 저장소

| 저장소 | 모델 | 실측 글 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS로 AI 목소리 복제: 영어 5문장 중 4문장을 정확히 읽었다](https://terryl.in/ko/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning) |

## 설치

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

에이전트에게 설치를 맡길 수도 있습니다.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

프로젝트 단위로 설치하려면 프로젝트 안의 `.claude/skills/omnivoice-tts` 또는 `.agents/skills/omnivoice-tts`에 넣으세요. skill이 보이지 않으면 에이전트를 다시 시작하세요.

Linux x86-64(Windows는 WSL2의 Ubuntu) 또는 macOS, Python 3.9+, `git`, `cmake`, C++ 컴파일러가 필요합니다. Vulkan을 쓰려면 Vulkan 헤더와 `glslc`가 필요합니다. 오디오 변환과 후처리를 하려면 `ffmpeg`를 설치하세요.

## 사용법

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say worker를 배포한 다음 로그를 확인했습니다.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex(`$`를 입력하거나 `/skills`에서 skill 선택)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say worker를 배포한 다음 로그를 확인했습니다.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### 그냥 말로 요청하기

```text
"Raise the anchor!"를 영국 억양의 노인 목소리로 읽어 줘, 3개 버전
OmniVoice로 대만어 "Lí tsia̍h-pá buē?"를 말해 줘
me.wav로 내 목소리를 클론해서(내용은 "Hello, this is a test") 이 단락을 프랑스어로 읽어 줘
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | 시스템, 도구, 설치된 파일 점검 |
| `setup` | 설치 계획을 보여 주고 승인을 받은 뒤 설치 |
| `say` | seed로 정해지는 음성으로 읽기 |
| `design` | 속성으로 만든 음성으로 읽기 |
| `clone` | 참조 녹음의 목소리로 읽기 |
| `codex-rule` | GPU를 쓰도록 Codex 샌드박스 밖에서 스크립트를 실행하는 규칙 출력 |

실행 결과는 기본적으로 `./omnivoice-tts-output/<time>-<name>/`에 저장됩니다. 원본 WAV는 `raw/`에 남고, 텍스트, 음성 설정 또는 참조 녹음, seed, 소요 시간, 라이선스는 `manifest.json`에 기록됩니다. `index.html` 미리보기에는 성공한 테이크가 텍스트와 함께 표시됩니다. ffmpeg가 있으면 테이크의 앞뒤 무음을 자르고 30 ms 페이드아웃을 넣은 뒤 -16 LUFS로 정규화하며, 기본으로 WAV와 MP3를, 요청하면 OGG도 만듭니다.

## 하드웨어

Vulkan은 Intel·AMD 내장 그래픽과 NVIDIA GPU를 지원합니다. CUDA는 NVIDIA GPU와 CUDA toolkit이 필요합니다. GPU가 없으면 CPU로 실행합니다. macOS(Apple Silicon 또는 Intel)에서는 audio.cpp가 Metal로 동작합니다. [설정 옵션과 실측 속도](../references/hardware.md)를 참고하세요.

Codex가 `GPU_NOT_VISIBLE`을 보고하면 [GPU 문제 해결 단계](../references/troubleshooting.md#gpu_not_visible)를 참고하세요.

## 할 수 없는 것

- 감정 제어나 자유로운 설명으로 음성 설계하기. [지원하는 속성](../references/voices.md#voice-design-attributes)을 참고하세요.
- 한자로 쓴 대만어 읽기. 대만어 로마자 표기(Tâi-lô)를 쓰세요.
- 모든 제품명을 정확히 읽기. [발음 우회 방법](../references/text-and-languages.md#english-product-names)을 참고하세요.

## 라이선스

OmniVoice 가중치는 **CC-BY-NC로, 비상업적 용도로만** 쓸 수 있습니다. 모델은 setup 단계에서 따로 내려받습니다. [Hugging Face 모델 카드](https://huggingface.co/k2-fsa/OmniVoice)

이 skill은 [MIT 라이선스](../LICENSE)입니다. OmniVoice 코드는 Apache 2.0입니다. 함께 들어 있는 tokenizer는 별도 라이선스를 따릅니다. [라이선스와 출처 정보](../references/license.md)

## 작성자의 다른 글

[게임 개발을 위한 AI 도구, 15개 언어](https://terryl.in/ko/blog)
