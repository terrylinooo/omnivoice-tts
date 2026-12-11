# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

Skill Claude Code dan Codex tidak resmi untuk menjalankan OmniVoice dari k2-fsa secara lokal dengan [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Fungsinya

- Menghasilkan suara secara offline dalam 646 bahasa, termasuk Hokkien Taiwan.
- Memakai suara otomatis, suara yang dirancang dari atribut, atau klon rekaman referensi yang boleh kamu gunakan.
- Mendukung tag pelafalan, konversi ke Mandarin Sederhana, batch JSON, dan beberapa take. Lihat [teks dan bahasa](../references/text-and-languages.md).

## Artikel terkait

- Uji model: [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning)
- Perbandingan suara bawaan TTS: [Menguji suara bawaan pada 12 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-builtin-voices)
- Perbandingan kloning suara: [Kloning suara AI: hasil uji 11 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-voice-cloning)

## Repo terkait

| Repo | Model | Artikel uji |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS untuk kloning suara dalam dua bahasa](https://terryl.in/id/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning) |

## Instalasi

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

Kamu juga bisa meminta agent untuk memasangnya.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

Untuk instalasi di satu proyek saja, gunakan `.claude/skills/omnivoice-tts` atau `.agents/skills/omnivoice-tts` di dalam proyek. Mulai ulang agent jika skill tidak muncul.

Membutuhkan Linux x86-64 (Ubuntu di WSL2 untuk Windows) atau macOS, Python 3.9+, `git`, `cmake`, dan compiler C++. Vulkan memerlukan header Vulkan dan `glslc`. Pasang `ffmpeg` untuk konversi dan pascaproses audio.

## Penggunaan

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say Saya men-deploy worker, lalu memeriksa log.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex (ketik `$` atau pilih skill lewat `/skills`)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say Saya men-deploy worker, lalu memeriksa log.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### Atau cukup minta langsung

```text
Bacakan "Raise the anchor!" dengan suara pria tua beraksen Inggris, 3 versi
Ucapkan "Lí tsia̍h-pá buē?" dalam bahasa Taiwan dengan OmniVoice
Klon suaraku dari me.wav (isinya "Hello, this is a test") lalu bacakan paragraf ini dalam bahasa Prancis
```

| Subperintah | Fungsi |
|---|---|
| `doctor` | Memeriksa sistem, tools, dan file yang terpasang |
| `setup` | Menampilkan rencana instalasi dan menunggu persetujuan sebelum memasang |
| `say` | Membaca dengan suara yang ditentukan oleh seed |
| `design` | Membaca dengan suara yang disusun dari atribut |
| `clone` | Membaca dengan suara dari rekaman referensi |
| `codex-rule` | Mencetak aturan agar skrip berjalan di luar sandbox Codex untuk akses GPU |

Setiap eksekusi secara default menulis ke `./omnivoice-tts-output/<time>-<name>/`. WAV asli disimpan di `raw/`, dan `manifest.json` mencatat teks, pengaturan suara atau referensi, seed, waktu, dan lisensi. Pratinjau `index.html` menampilkan take yang berhasil beserta teksnya. Dengan ffmpeg, take dipangkas, diberi fade-out 30 ms, dan dinormalisasi ke -16 LUFS, dalam WAV dan MP3 secara default serta OGG jika diminta.

## Perangkat keras

Vulkan mendukung grafis terintegrasi Intel dan AMD serta GPU NVIDIA. CUDA membutuhkan NVIDIA dan CUDA toolkit. Tanpa GPU, CPU dipakai. Di macOS (Apple Silicon atau Intel), audio.cpp berjalan dengan Metal. Lihat [opsi penyiapan dan kecepatan terukur](../references/hardware.md).

Jika Codex melaporkan `GPU_NOT_VISIBLE`, lihat [langkah pemecahan masalah GPU](../references/troubleshooting.md#gpu_not_visible).

## Yang tidak bisa dilakukan

- Mengatur emosi atau merancang suara dari deskripsi bebas. Lihat [atribut yang didukung](../references/voices.md#voice-design-attributes).
- Membaca Hokkien Taiwan yang ditulis dengan aksara Han. Gunakan Tâi-lô.
- Melafalkan semua nama produk dengan benar. Lihat [cara mengakali pelafalan](../references/text-and-languages.md#english-product-names).

## Lisensi

Bobot OmniVoice berlisensi **CC-BY-NC, hanya untuk penggunaan nonkomersial**. Setup mengunduh model secara terpisah. [Model card di Hugging Face](https://huggingface.co/k2-fsa/OmniVoice)

Skill ini berlisensi [MIT](../LICENSE). Kode OmniVoice berlisensi Apache 2.0. Tokenizer yang disertakan punya lisensi tersendiri. [Detail lisensi dan atribusi](../references/license.md)

## Lainnya dari penulis

[Tools AI untuk pengembangan game, dalam 15 bahasa](https://terryl.in/id/blog)
