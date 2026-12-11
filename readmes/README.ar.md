# omnivoice-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

skill غير رسمي لـ Claude Code وCodex لتشغيل OmniVoice من k2-fsa محليًا باستخدام [audio.cpp](https://github.com/0xShug0/audio.cpp).

## ماذا يفعل

- يولّد كلامًا دون اتصال بالإنترنت بـ 646 لغة، منها الهوكيين التايوانية.
- يستخدم صوتًا تلقائيًا، أو صوتًا مصممًا من سمات، أو نسخة من تسجيل مرجعي يحق لك استخدامه.
- يدعم وسوم النطق، والتحويل إلى الصينية المبسطة، ودفعات JSON، وعدة نسخ. راجع [النص واللغات](../references/text-and-languages.md).

## مقالات ذات صلة

- تجربة النموذج: [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning)
- مقارنة الأصوات المدمجة في TTS: [أصوات جاهزة: مقارنة 12 نموذجًا مفتوح المصدر لتحويل النص إلى كلام](https://terryl.in/ar/blog/open-source-tts-builtin-voices)
- مقارنة استنساخ الصوت: [استنساخ الصوت مجانًا: جرّبت 11 نموذجًا مفتوح المصدر](https://terryl.in/ar/blog/open-source-tts-voice-cloning)

## مستودعات ذات صلة

| المستودع | النموذج | مقال التجربة |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS لاستنساخ الصوت: اختبار النطق بالصينية والإنجليزية](https://terryl.in/ar/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) ⭐ | OmniVoice | [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning) |

## التثبيت

Claude Code

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.claude/skills/omnivoice-tts
```

Codex

```sh
git clone https://github.com/terrylinooo/omnivoice-tts ~/.agents/skills/omnivoice-tts
```

يمكنك أيضًا أن تطلب من الوكيل تثبيته.

```text
Install this skill: https://github.com/terrylinooo/omnivoice-tts
```

للتثبيت في مشروع واحد فقط، استخدم `.claude/skills/omnivoice-tts` أو `.agents/skills/omnivoice-tts` داخل المشروع. أعد تشغيل الوكيل إذا لم يظهر الـ skill.

يتطلب Linux x86-64 (أو Ubuntu على WSL2 في Windows) أو macOS، وPython 3.9+، و`git`، و`cmake`، ومترجم C++. يحتاج Vulkan إلى ترويسات Vulkan و`glslc`. ثبّت `ffmpeg` لتحويل الصوت ومعالجته.

## الاستخدام

Claude Code

```text
/omnivoice-tts doctor
/omnivoice-tts setup
/omnivoice-tts say نشرتُ الـ worker، ثم راجعتُ السجلات.
/omnivoice-tts design male, elderly, very low pitch, british accent | Raise the anchor, you lazy dogs!
/omnivoice-tts design female, young adult, whisper | The door is open.
/omnivoice-tts clone me.wav "Welcome to the station." 3 versions
```

Codex (اكتب `$` أو اختر الـ skill عبر `/skills`)

```text
$omnivoice-tts doctor
$omnivoice-tts setup
$omnivoice-tts say نشرتُ الـ worker، ثم راجعتُ السجلات.
$omnivoice-tts design male, middle-aged, low pitch | Welcome aboard.
$omnivoice-tts design female, young adult, whisper | The door is open.
```

### أو اطلبها بكلامك

```text
اقرأ «Raise the anchor!» بصوت رجل مسن بلكنة بريطانية، 3 نسخ
قل «Lí tsia̍h-pá buē?» بالتايوانية باستخدام OmniVoice
انسخ صوتي من me.wav (يقول «Hello, this is a test») واقرأ هذه الفقرة بالفرنسية
```

| الأمر الفرعي | ماذا يفعل |
|---|---|
| `doctor` | يفحص النظام والأدوات والملفات المثبتة |
| `setup` | يعرض خطة التثبيت وينتظر موافقتك قبل التثبيت |
| `say` | يقرأ بصوت يحدده الـ seed |
| `design` | يقرأ بصوت مبني من سمات |
| `clone` | يقرأ بصوت تسجيل مرجعي |
| `codex-rule` | يطبع قاعدة لتشغيل السكربت خارج sandbox الخاص بـ Codex للوصول إلى GPU |

يكتب كل تشغيل افتراضيًا إلى `./omnivoice-tts-output/<time>-<name>/`. تبقى ملفات WAV الأصلية في `raw/`، ويسجّل `manifest.json` النص وإعدادات الصوت أو المرجع والـ seeds والتوقيت والترخيص. تعرض معاينة `index.html` النسخ الناجحة مع نصوصها. مع ffmpeg تُقص النسخ ويُضاف لها تلاشٍ لمدة 30 ms وتُوحَّد إلى -16 LUFS، بصيغتي WAV وMP3 افتراضيًا وOGG عند الطلب.

## العتاد

يدعم Vulkan بطاقات Intel وAMD المدمجة وبطاقات NVIDIA. يتطلب CUDA بطاقة NVIDIA وCUDA toolkit. وعند غياب GPU يعمل على CPU. على macOS (Apple Silicon أو Intel) يعمل audio.cpp عبر Metal. راجع [خيارات الإعداد والسرعات المقيسة](../references/hardware.md).

إذا أبلغ Codex عن `GPU_NOT_VISIBLE`، فراجع [خطوات حل مشكلات GPU](../references/troubleshooting.md#gpu_not_visible).

## ما لا يستطيع فعله

- التحكم في المشاعر أو تصميم الأصوات من أوصاف حرة. راجع [السمات المدعومة](../references/voices.md#voice-design-attributes).
- قراءة الهوكيين التايوانية المكتوبة بالحروف الصينية. استخدم Tâi-lô.
- نطق كل أسماء المنتجات نطقًا صحيحًا. راجع [حلول بديلة للنطق](../references/text-and-languages.md#english-product-names).

## الترخيص

أوزان OmniVoice مرخّصة بـ **CC-BY-NC، للاستخدام غير التجاري فقط**. يُنزّل الإعداد النموذج بشكل منفصل. [بطاقة النموذج على Hugging Face](https://huggingface.co/k2-fsa/OmniVoice)

الـ skill مرخّص بـ [رخصة MIT](../LICENSE). شيفرة OmniVoice مرخّصة بـ Apache 2.0. وللـ tokenizer المرفق ترخيص منفصل. [تفاصيل الترخيص والإسناد](../references/license.md)

## المزيد من المؤلف

[أدوات ذكاء اصطناعي لتطوير الألعاب، بـ 15 لغة](https://terryl.in/ar/blog)
