# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill Claude Code et Codex non officiel pour exécuter OmniVoice de k2-fsa en local avec [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Ce qu'il fait

- Génère de la parole hors ligne dans 646 langues, dont le hokkien taïwanais.
- Utilise une voix automatique, une voix conçue à partir d'attributs ou le clone d'un enregistrement de référence que vous avez le droit d'utiliser.
- Prend en charge les balises de prononciation, la conversion en chinois simplifié, les lots JSON et les prises multiples. Voir [texte et langues](../references/text-and-languages.md).

## Articles liés

- Test du modèle: [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning)
- Comparatif des voix intégrées TTS: [Synthèse vocale gratuite : les voix intégrées de 12 modèles](https://terryl.in/fr/blog/open-source-tts-builtin-voices)
- Comparatif du clonage vocal: [Clonage de voix en local avec 11 modèles open source gratuits](https://terryl.in/fr/blog/open-source-tts-voice-cloning)

## Dépôts liés

| Dépôt | Modèle | Article de test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS à l’essai : le clonage de voix](https://terryl.in/fr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning) |

## Installation

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

Vous pouvez aussi demander à votre agent de l'installer.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

Pour une installation limitée à un projet, utilisez `.claude/skills/omnivoice-tts` ou `.agents/skills/omnivoice-tts` dans le projet. Redémarrez l'agent si le skill n'apparaît pas.

Nécessite Linux x86-64 (Ubuntu sous WSL2 pour Windows) ou macOS, Python 3.9+, `git`, `cmake` et un compilateur C++. Vulkan nécessite les en-têtes Vulkan et `glslc`. Installez `ffmpeg` pour la conversion audio et le post-traitement.

## Utilisation

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say J'ai déployé le worker, puis j'ai vérifié les logs.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex (tapez `$` ou choisissez le skill avec `/skills`)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say J'ai déployé le worker, puis j'ai vérifié les logs.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### Ou dites-le simplement

```text
Lis « Raise the anchor! » avec une voix de vieil homme à l'accent britannique, 3 versions
Dis « Lí tsia̍h-pá buē? » en taïwanais avec OmniVoice
Clone ma voix à partir de me.wav (elle dit « Hello, this is a test ») et lis ce paragraphe en français
```

| Sous-commande | Rôle |
|---|---|
| `doctor` | Vérifie le système, les outils et les fichiers installés |
| `setup` | Affiche le plan d'installation et attend votre accord avant d'installer |
| `say` | Lit avec une voix déterminée par le seed |
| `design` | Lit avec une voix construite à partir d'attributs |
| `clone` | Lit avec la voix d'un enregistrement de référence |
| `codex-rule` | Affiche une règle pour exécuter le script hors du sandbox Codex et accéder au GPU |

Chaque exécution écrit par défaut dans `./omnivoice-tts-output/<time>-<name>/`. Les WAV d'origine restent dans `raw/`, et `manifest.json` enregistre le texte, les réglages de voix ou la référence, les seeds, la durée et la licence. L'aperçu `index.html` liste les prises réussies avec leur texte. Avec ffmpeg, les prises sont coupées, reçoivent un fondu de sortie de 30 ms et sont normalisées à -16 LUFS, en WAV et MP3 par défaut et en OGG sur demande.

## Matériel

Vulkan prend en charge les GPU intégrés Intel et AMD ainsi que les GPU NVIDIA. CUDA nécessite une carte NVIDIA et le CUDA toolkit. Le CPU sert de solution de repli. Sous macOS (Apple Silicon ou Intel), audio.cpp utilise Metal. Voir [options d'installation et vitesses mesurées](../references/hardware.md).

Si Codex signale `GPU_NOT_VISIBLE`, suivez les [étapes de dépannage GPU](../references/troubleshooting.md#gpu_not_visible).

## Ce qu'il ne fait pas

- Contrôler l'émotion ou concevoir des voix à partir de descriptions libres. Voir les [attributs pris en charge](../references/voices.md#voice-design-attributes).
- Lire le hokkien taïwanais écrit en caractères chinois. Utilisez le Tâi-lô.
- Prononcer correctement tous les noms de produits. Voir les [solutions de contournement](../references/text-and-languages.md#english-product-names).

## Licence

Les poids d'OmniVoice sont sous **CC-BY-NC, usage non commercial uniquement**. Le setup télécharge le modèle séparément. [Fiche du modèle sur Hugging Face](https://huggingface.co/k2-fsa/OmniVoice)

Le skill est sous [licence MIT](../LICENSE). Le code d'OmniVoice est sous Apache 2.0. Le tokenizer inclus a sa propre licence. [Détails sur les licences et l'attribution](../references/license.md)

## Du même auteur

[Outils d'IA pour le développement de jeux, en 15 langues](https://terryl.in/fr/blog)
