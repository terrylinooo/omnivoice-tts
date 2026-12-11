# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

k2-fsa'nın OmniVoice modelini [audio.cpp](https://github.com/0xShug0/audio.cpp) ile yerelde çalıştıran, resmi olmayan bir Claude Code ve Codex skill'i.

## Neler yapar

- Tayvan Hokkiencesi dahil 646 dilde çevrimdışı konuşma üretir.
- Otomatik bir ses, özelliklerden tasarlanmış bir ses ya da kullanma hakkın olan bir referans kaydın klonunu kullanır.
- Telaffuz etiketlerini, Basitleştirilmiş Çinceye dönüştürmeyi, JSON toplu işlerini ve birden çok çekimi destekler. Bkz. [metin ve diller](../references/text-and-languages.md).

## İlgili yazılar

- Model testi: [OmniVoice ile 600 dilde ses klonlama: ticari olmayan TTS](https://terryl.in/tr/blog/omnivoice-voice-cloning)
- TTS yerleşik ses karşılaştırması: [Ücretsiz metin seslendirme: 12 açık kaynak TTS’de yerleşik ses](https://terryl.in/tr/blog/open-source-tts-builtin-voices)
- Ses klonlama karşılaştırması: [11 açık kaynaklı modelle ses klonlama: Türkçe ve İngilizce testi](https://terryl.in/tr/blog/open-source-tts-voice-cloning)

## İlgili depolar

| Depo | Model | Test yazısı |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Ses klonlama testinde VoxCPM2 plaza dilini okuyabiliyor mu?](https://terryl.in/tr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Ücretsiz yapay zeka seslendirme: Kokoro TTS ile oyun sesi](https://terryl.in/tr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS ile ses klonlama ve tek cümleyle ses tasarımı](https://terryl.in/tr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 ile harici GPU olmadan ses klonlama](https://terryl.in/tr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: ücretsiz yapay zekâ ile ses klonlama, CPU'da bile](https://terryl.in/tr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS ses klonlama: Intel GPU ile cümle başına ~8 sn](https://terryl.in/tr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS ile ücretsiz ses klonlama: dizüstü CPU yeterli](https://terryl.in/tr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS ile ses klonlama: İngilizce test sonuçları](https://terryl.in/tr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 ile ses klonlama: ticari kullanım da ücretsiz](https://terryl.in/tr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [OmniVoice ile 600 dilde ses klonlama: ticari olmayan TTS](https://terryl.in/tr/blog/omnivoice-voice-cloning) |

## Kurulum

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

Kurulumu ajanından da isteyebilirsin.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

Yalnızca bir projeye kurmak için proje içinde `.claude/skills/omnivoice-tts` veya `.agents/skills/omnivoice-tts` kullan. Skill görünmezse ajanı yeniden başlat.

Linux x86-64 (Windows'ta WSL2 üzerinde Ubuntu) veya macOS, Python 3.9+, `git`, `cmake` ve bir C++ derleyicisi gerekir. Vulkan için Vulkan başlık dosyaları ve `glslc` gerekir. Ses dönüştürme ve son işleme için `ffmpeg` kur.

## Kullanım

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say Worker'ı deploy ettim, sonra logları kontrol ettim.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex (`$` yaz ya da skill'i `/skills` ile seç)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say Worker'ı deploy ettim, sonra logları kontrol ettim.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### Ya da düz cümleyle iste

```text
"Raise the anchor!" cümlesini İngiliz aksanlı yaşlı bir adam sesiyle oku, 3 versiyon
OmniVoice ile Tayvanca "Lí tsia̍h-pá buē?" de
Sesimi me.wav'dan klonla (kayıtta "Hello, this is a test" diyor) ve bu paragrafı Fransızca oku
```

| Alt komut | Ne yapar |
|---|---|
| `doctor` | Sistemi, araçları ve kurulu dosyaları kontrol eder |
| `setup` | Kurulum planını gösterir, kurmadan önce onayını bekler |
| `say` | Seed'e göre belirlenen bir sesle okur |
| `design` | Özelliklerden oluşturulan bir sesle okur |
| `clone` | Referans kaydın sesiyle okur |
| `codex-rule` | GPU erişimi için betiği Codex sandbox'ı dışında çalıştıran bir kural yazdırır |

Her çalıştırma varsayılan olarak `./omnivoice-tts-output/<time>-<name>/` klasörüne yazar. Orijinal WAV dosyaları `raw/` içinde kalır; metin, ses ayarları ya da referans, seed'ler, süre ve lisans `manifest.json` dosyasına kaydedilir. `index.html` önizlemesi başarılı çekimleri metinleriyle listeler. ffmpeg varsa çekimler kırpılır, 30 ms fade-out uygulanır ve -16 LUFS'a normalize edilir; varsayılan çıktı WAV ve MP3'tür, istenirse OGG de üretilir.

## Donanım

Vulkan, Intel ve AMD tümleşik grafiklerini ve NVIDIA GPU'larını destekler. CUDA için NVIDIA ve CUDA toolkit gerekir. GPU yoksa CPU kullanılır. macOS'ta (Apple Silicon veya Intel) audio.cpp Metal ile çalışır. Bkz. [kurulum seçenekleri ve ölçülen hızlar](../references/hardware.md).

Codex `GPU_NOT_VISIBLE` bildirirse [GPU sorun giderme adımlarına](../references/troubleshooting.md#gpu_not_visible) bak.

## Neler yapamaz

- Duyguyu kontrol etmek veya serbest açıklamalardan ses tasarlamak. Bkz. [desteklenen özellikler](../references/voices.md#voice-design-attributes).
- Çince karakterlerle yazılmış Tayvan Hokkiencesini okumak. Tâi-lô kullan.
- Her ürün adını doğru telaffuz etmek. Bkz. [telaffuz için geçici çözümler](../references/text-and-languages.md#english-product-names).

## Lisans

OmniVoice ağırlıkları **CC-BY-NC lisanslıdır, yalnızca ticari olmayan kullanım içindir**. Setup, modeli ayrıca indirir. [Hugging Face model kartı](https://huggingface.co/k2-fsa/OmniVoice)

Skill [MIT lisanslıdır](../LICENSE). OmniVoice kodu Apache 2.0'dır. Birlikte gelen tokenizer'ın ayrı bir lisansı vardır. [Lisans ve atıf ayrıntıları](../references/license.md)

## Yazarın diğer içerikleri

[Oyun geliştirme için yapay zekâ araçları, 15 dilde](https://terryl.in/tr/blog)
