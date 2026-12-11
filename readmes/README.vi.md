# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

Một skill không chính thức cho Claude Code và Codex để chạy OmniVoice của k2-fsa trên máy bằng [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Skill làm được gì

- Tạo giọng nói ngoại tuyến bằng 646 ngôn ngữ, gồm cả tiếng Mân Nam Đài Loan.
- Dùng giọng tự động, giọng thiết kế từ thuộc tính, hoặc bản sao của một bản ghi tham chiếu mà bạn có quyền sử dụng.
- Hỗ trợ thẻ phát âm, chuyển sang tiếng Trung giản thể, chạy lô bằng JSON và nhiều bản thu. Xem [văn bản và ngôn ngữ](../references/text-and-languages.md).

## Bài viết liên quan

- Thử nghiệm mô hình: [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning)
- So sánh giọng có sẵn của TTS: [12 mô hình TTS mã nguồn mở: so sánh giọng đọc có sẵn](https://terryl.in/vi/blog/open-source-tts-builtin-voices)
- So sánh nhân bản giọng nói: [Thử nhân bản giọng nói bằng AI với 11 mô hình TTS mã nguồn mở](https://terryl.in/vi/blog/open-source-tts-voice-cloning)

## Repo liên quan

| Repo | Mô hình | Bài thử nghiệm |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning) |

## Cài đặt

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

Bạn cũng có thể nhờ agent cài giúp.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

Để cài cho riêng một dự án, dùng `.claude/skills/omnivoice-tts` hoặc `.agents/skills/omnivoice-tts` trong dự án. Khởi động lại agent nếu skill không hiện ra.

Cần Linux x86-64 (Ubuntu trên WSL2 với Windows) hoặc macOS, Python 3.9+, `git`, `cmake` và trình biên dịch C++. Vulkan cần header Vulkan và `glslc`. Cài `ffmpeg` để chuyển đổi và hậu kỳ âm thanh.

## Cách dùng

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say Tôi đã deploy worker, rồi kiểm tra log.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex (gõ `$` hoặc chọn skill bằng `/skills`)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say Tôi đã deploy worker, rồi kiểm tra log.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### Hoặc chỉ cần nói

```text
Đọc "Raise the anchor!" bằng giọng ông già giọng Anh, 3 phiên bản
Nói "Lí tsia̍h-pá buē?" bằng tiếng Đài với OmniVoice
Sao chép giọng tôi từ me.wav (nội dung là "Hello, this is a test") và đọc đoạn này bằng tiếng Pháp
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Kiểm tra hệ thống, công cụ và các tệp đã cài |
| `setup` | Hiển thị kế hoạch cài đặt và chờ bạn đồng ý rồi mới cài |
| `say` | Đọc bằng giọng do seed quyết định |
| `design` | Đọc bằng giọng dựng từ thuộc tính |
| `clone` | Đọc bằng giọng của bản ghi tham chiếu |
| `codex-rule` | In ra quy tắc để chạy script bên ngoài sandbox của Codex nhằm dùng GPU |

Mỗi lần chạy mặc định ghi vào `./omnivoice-tts-output/<time>-<name>/`. Các tệp WAV gốc nằm trong `raw/`, còn `manifest.json` ghi lại văn bản, thiết lập giọng hoặc bản tham chiếu, seed, thời gian và giấy phép. Trang xem trước `index.html` liệt kê các bản thu thành công kèm văn bản. Khi có ffmpeg, các bản thu được cắt khoảng lặng, fade-out 30 ms và chuẩn hóa về -16 LUFS, mặc định xuất WAV và MP3, xuất OGG khi cần.

## Phần cứng

Vulkan hỗ trợ đồ họa tích hợp Intel, AMD và GPU NVIDIA. CUDA cần NVIDIA và CUDA toolkit. Không có GPU thì chạy bằng CPU. Trên macOS (Apple Silicon hoặc Intel), audio.cpp chạy bằng Metal. Xem [các tùy chọn cài đặt và tốc độ đo được](../references/hardware.md).

Nếu Codex báo `GPU_NOT_VISIBLE`, xem [các bước xử lý sự cố GPU](../references/troubleshooting.md#gpu_not_visible).

## Skill không làm được gì

- Điều khiển cảm xúc hoặc thiết kế giọng từ mô tả tự do. Xem [các thuộc tính được hỗ trợ](../references/voices.md#voice-design-attributes).
- Đọc tiếng Mân Nam Đài Loan viết bằng chữ Hán. Hãy dùng Tâi-lô.
- Đọc đúng mọi tên sản phẩm. Xem [cách xử lý phát âm](../references/text-and-languages.md#english-product-names).

## Giấy phép

Trọng số OmniVoice theo **CC-BY-NC, chỉ dùng cho mục đích phi thương mại**. Bước setup tải mô hình riêng. [Model card trên Hugging Face](https://huggingface.co/k2-fsa/OmniVoice)

Skill dùng [giấy phép MIT](../LICENSE). Mã nguồn OmniVoice theo Apache 2.0. Tokenizer đi kèm có giấy phép riêng. [Chi tiết giấy phép và ghi công](../references/license.md)

## Thêm từ tác giả

[Công cụ AI cho phát triển game, bằng 15 ngôn ngữ](https://terryl.in/vi/blog)
