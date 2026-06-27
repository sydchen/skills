---
name: translate-bilingual-subtitles
description: Convert English subtitle files into bilingual Traditional Chinese-English subtitle files. Use when Codex needs to translate .srt subtitle text, preserve subtitle indexes and timestamps, create dual-language subtitles, produce .zh-Hant.en.srt or similar bilingual SRT output, or validate subtitle formatting after translation.
---

# Translate Bilingual Subtitles

## Goal

Convert an English `.srt` subtitle file into a bilingual subtitle file with Traditional Chinese and English in each cue.

Default output style:

```srt
1
00:00:00,000 --> 00:00:02,500
繁體中文字幕
Original English subtitle
```

## Workflow

1. Read the source `.srt` file.
2. Ignore subtitle indexes and timestamp lines when translating.
3. Translate only subtitle text into natural Traditional Chinese.
4. Preserve the original index, timestamp, cue order, and English text.
5. Write a new `.srt` file rather than overwriting the source.
6. Validate the output with `scripts/convert_srt.py --validate`.

## Output Rules

- Default output path: append `.zh-Hant.en.srt` before the final `.srt`.
  - Example: `episode.en.srt` -> `episode.en.zh-Hant.en.srt`
- For transcript files whose basename already ends with an audio/video extension before `.srt`, drop that media extension and write a plain `.srt` file.
  - Example: `apple_podcast_1000763242591.wav.srt` -> `apple_podcast_1000763242591.srt`
  - Applies to `.wav.srt`, `.mp3.srt`, `.m4a.srt`, and `.mp4.srt`.
- Put Traditional Chinese first and original English second unless the user asks for another order.
- Keep each cue concise enough for subtitles. Prefer natural spoken Traditional Chinese over literal word-by-word translation.
- Preserve line breaks only when they help readability. It is acceptable to merge multi-line English cue text for translation, then keep the original English lines below.
- Do not translate proper names unless they have a common Traditional Chinese rendering.
- Do not add explanations, vocabulary notes, Markdown, or extra metadata inside the `.srt`.
- Use UTF-8.

## Script

Use `scripts/convert_srt.py` for deterministic parsing, writing, and validation.

Typical process:

1. Extract cues as JSON for translation:

```bash
python3 /path/to/skill/scripts/convert_srt.py input.en.srt --dump-json /tmp/cues.json
```

2. Translate each cue text into Traditional Chinese.

3. Create a JSON translation map shaped like:

```json
{
  "1": "第一段繁體中文字幕",
  "2": "第二段繁體中文字幕"
}
```

4. Build the bilingual SRT:

```bash
python3 /path/to/skill/scripts/convert_srt.py input.en.srt --translations /tmp/translations.json --output input.zh-Hant.en.srt
```

5. Validate:

```bash
python3 /path/to/skill/scripts/convert_srt.py input.zh-Hant.en.srt --validate
```

For short files, Codex may create the translation JSON manually. For long files, process cues in batches and keep translations keyed by cue index.

## Validation Checklist

- Every cue has an index, timestamp, Traditional Chinese line, and English line.
- Timestamp lines are unchanged from the source.
- Cue count matches the source.
- No cue contains Markdown bullets, tables, commentary, or tabular output.
- No blank translation lines remain unless the original cue is non-speech such as music or silence.

## Final Response

After writing the bilingual subtitle file, respond briefly in Traditional Chinese with:

- the output path
- the number of subtitle cues converted
- any limitation, such as unclear source text, missing cues, or untranslated non-speech markers
