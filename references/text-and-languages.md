# Text and languages

## Chinese conversion

OpenCC `t2s` converts characters when `--language` is `zh`, `auto`, or omitted. Set `--language ja` to preserve Japanese kanji, or use `--no-t2s` to skip conversion.

In an audio.cpp Q8 GGUF test of 20 mixed Chinese-English lines, 14 Traditional and 15 Simplified lines were fully correct. Traditional errors included 下週 as “下收”, 帶著 as “大拙” and Slack as “select”. Simplified errors were all in English words.

## English product names

React came out as “Reactor”. Three.js, Midjourney and Cloudflare Workers also caused errors. Try another seed or [CMU phoneme tags](voices.md#tags-inside-the-text).

## Steps

Keep the default 32 steps. In Q8 testing, `--steps 16` ran twice as fast, but fully correct lines dropped from 13 to 9 when checked with Whisper.

## Languages

- Use codes with `--language`, such as `en`, `ja` or `ko`.
- If Arabic yields an unsupported-language error, use `arb`. OmniVoice rejects `ar` and `Arabic`.
- For Taiwanese Hokkien use `nan`. Convert to Tai-lo first, e.g. `Lí tsia̍h-pá buē? Kin-á-ji̍t thinn-khì tsin hó.`

Of 581,000 training hours, about 206,000 were English, 111,000 Chinese and 17.5 Taiwanese. In Q8 tests, English and French performed best, followed by Simplified Chinese, Japanese and Korean. German, Spanish, Portuguese, Russian, Indonesian, Italian, Turkish and Arabic had more errors. Vietnamese performed worst. Mixed English terms such as CLI and Claude Code caused most errors.

## Batches and options

Pass `--jobs lines.json` with a nonempty JSON list of strings or objects. Each object needs `text`. The script fills in missing `id` values, and `language` and `instruct` override `--language` and `--voice` for that line. `design` requires attributes from `--voice` or an `instruct` value on every line. Takes with the same seed, attributes and language share a model load.

```json
[{"id": "l01", "text": "..."}, {"id": "l02", "text": "Guá bîn-á-tsài beh khì Tâi-lâm tshuē pîng-iú.", "language": "nan"}, {"id": "l03", "text": "Welcome to the base.", "instruct": "female, young adult, japanese accent"}]
```

Use `--n` for 1–10 takes per line (default 1). Seeds are random unless you pass `--seed`, which sets the first seed and increments by one for each additional take. `--request` saves the user's wording, `--name` names the run, and `--out-dir` sets the output parent. Use `--threads` to change the default of 6 threads, `--loudness` to change the target, `--no-post` for raw WAV only, or `--dry-run` to print the run commands without generating.

## Checking

```text
whisper <file>.mp3 --model large-v3 --language zh --output_format txt
```

Compare the transcript with the input after converting both to Simplified, removing punctuation and spaces, and lowercasing English. Listen when they disagree. Whisper can mistake Claude for Cloud or transcribe `[laughter]` as “哼”. Check Taiwanese and dialect clips by ear. Try another seed for misread lines.
