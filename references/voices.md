# Voices

`say` generates a voice per seed. Use a reference if 1–2 second lines come out poorly.

## Voice design attributes

Combine fixed attributes with commas, e.g. `--voice "female, young adult, high pitch, british accent"`. Free-form descriptions are ignored.

| Category | Values |
|---|---|
| Gender | male, female |
| Age | child, teenager, young adult, middle-aged, elderly |
| Pitch | very low pitch, low pitch, moderate pitch, high pitch, very high pitch |
| Style | whisper |
| English accent | american, british, australian, canadian, indian, chinese, korean, japanese, portuguese, russian accent |
| Chinese dialect | 12 dialects, including 四川话, 东北话, 河南话, 陕西话 |

Accents require English text and dialects require Chinese. Voice design was trained on English and Chinese, so other languages are less stable. Try several takes for dialects or whisper. Sichuan read 火锅 as “火来”, Northeastern made a similar error, and whisper read 钥匙 as “箭矢”.

## Tags inside the text

- 13 nonverbal tags, including `[laughter]` and `[sigh]`. Put them inline as in `"[laughter] You really scared me."`
- Pinyin with tone numbers for polyphonic Chinese characters, e.g. `打ZHE2出售` or `HANG2业`. Without the tag, 行業 was heard as “行街”.
- CMU phonemes in brackets, e.g. `[B EY1 S]`.

## Cloning

Pass a clean 3–10 s recording with one speaker and no music, background noise or echo as `--ref`. Longer references take more time at each inference step and can sound worse. Use WAV or let ffmpeg convert formats such as M4A and MP3. For other languages, prefer a native speaker.

Always pass the exact transcript with `--ref-text` or `--ref-text-file` for steadier results.
