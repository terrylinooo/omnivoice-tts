# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

k2-fsa の OmniVoice を [audio.cpp](https://github.com/0xShug0/audio.cpp) でローカル実行する、非公式の Claude Code / Codex 用 skill です。

## できること

- 台湾語（台湾閩南語）を含む 646 言語の音声をオフラインで生成します。
- 自動ボイス、属性から設計したボイス、または使用権のある参照録音のクローンを使えます。
- 発音タグ、簡体字変換、JSON バッチ、複数テイクに対応しています。詳しくは[テキストと言語](../references/text-and-languages.md)を参照してください。

## 関連記事

- モデル実測：[OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning)
- TTS 内蔵音声の比較：[無料でAI読み上げ：オープンソースTTS 12種の内蔵音声比較](https://terryl.in/ja/blog/open-source-tts-builtin-voices)
- 音声クローンの比較：[ボイスクローン比較：無料で使えるオープンソースTTS 11種を検証](https://terryl.in/ja/blog/open-source-tts-voice-cloning)

## 関連リポジトリ

| リポジトリ | モデル | 実測記事 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTSのボイスクローンを試す：中国語と英語のみ](https://terryl.in/ja/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning) |

## インストール

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

エージェントにインストールを頼むこともできます。

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

プロジェクト単位で入れる場合は、プロジェクト内の `.claude/skills/omnivoice-tts` か `.agents/skills/omnivoice-tts` に置きます。skill が表示されなければエージェントを再起動してください。

Linux x86-64（Windows では WSL2 上の Ubuntu）または macOS、Python 3.9+、`git`、`cmake`、C++ コンパイラが必要です。Vulkan には Vulkan ヘッダーと `glslc` が必要です。音声の変換と後処理には `ffmpeg` をインストールしてください。

## 使い方

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say worker をデプロイして、ログを確認しました。
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex（`$` を入力するか `/skills` で skill を選択）

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say worker をデプロイして、ログを確認しました。
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### 自然な言葉で頼む

```text
「Raise the anchor!」をイギリス訛りの老人の声で読んで、3 テイク
OmniVoice で台湾語の「Lí tsia̍h-pá buē?」を読んで
me.wav から私の声をクローンして（中身は「Hello, this is a test」）、この段落をフランス語で読んで
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | システム、ツール、インストール済みファイルを確認 |
| `setup` | インストール計画を表示し、承認を待ってからインストール |
| `say` | seed で決まるボイスで読み上げ |
| `design` | 属性から組み立てたボイスで読み上げ |
| `clone` | 参照録音の声で読み上げ |
| `codex-rule` | GPU を使うため、Codex のサンドボックス外でスクリプトを実行するルールを出力 |

実行結果はデフォルトで `./omnivoice-tts-output/<time>-<name>/` に書き出されます。元の WAV は `raw/` に残り、テキスト、ボイス設定または参照録音、seed、処理時間、ライセンスは `manifest.json` に記録されます。`index.html` のプレビューには成功したテイクがテキスト付きで並びます。ffmpeg があれば、テイクは無音部分のトリム、30 ms のフェードアウト、-16 LUFS へのノーマライズを経て、デフォルトで WAV と MP3、指定すれば OGG でも出力されます。

## ハードウェア

Vulkan は Intel・AMD の内蔵 GPU と NVIDIA GPU に対応します。CUDA には NVIDIA GPU と CUDA toolkit が必要です。GPU がなければ CPU で動きます。macOS（Apple Silicon または Intel）では audio.cpp が Metal で動作します。[セットアップの選択肢と実測速度](../references/hardware.md)を参照してください。

Codex が `GPU_NOT_VISIBLE` を返す場合は、[GPU のトラブルシューティング手順](../references/troubleshooting.md#gpu_not_visible)を参照してください。

## できないこと

- 感情の制御や、自由な記述からのボイス設計。[対応している属性](../references/voices.md#voice-design-attributes)を参照してください。
- 漢字表記の台湾語の読み上げ。台湾閩南語ローマ字（Tâi-lô）を使ってください。
- すべての製品名を正しく読むこと。[発音の回避策](../references/text-and-languages.md#english-product-names)を参照してください。

## ライセンス

OmniVoice の重みは **CC-BY-NC で、非商用利用のみ**です。モデルは setup 時に別途ダウンロードされます。[Hugging Face のモデルカード](https://huggingface.co/k2-fsa/OmniVoice)

この skill は [MIT ライセンス](../LICENSE)です。OmniVoice のコードは Apache 2.0 です。同梱の tokenizer には別のライセンスがあります。[ライセンスと帰属の詳細](../references/license.md)

## 作者のその他の記事

[ゲーム開発のための AI ツール（15 言語）](https://terryl.in/ja/blog)
