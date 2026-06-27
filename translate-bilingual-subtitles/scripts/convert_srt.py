#!/usr/bin/env python3
"""Parse, build, and validate bilingual SRT subtitle files."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path


TIMESTAMP_RE = re.compile(
    r"^\d{2}:\d{2}:\d{2},\d{3}\s+-->\s+\d{2}:\d{2}:\d{2},\d{3}(?:\s+.*)?$"
)


@dataclass
class Cue:
    index: str
    timestamp: str
    text_lines: list[str]

    @property
    def text(self) -> str:
        return " ".join(line.strip() for line in self.text_lines if line.strip())


def parse_srt(path: Path) -> list[Cue]:
    raw = path.read_text(encoding="utf-8-sig")
    blocks = re.split(r"\n\s*\n", raw.strip())
    cues: list[Cue] = []

    for block_no, block in enumerate(blocks, start=1):
        lines = [line.rstrip("\r") for line in block.splitlines()]
        lines = [line for line in lines if line.strip()]
        if not lines:
            continue
        if len(lines) < 2:
            raise ValueError(f"Block {block_no} is incomplete")
        index = lines[0].strip()
        timestamp = lines[1].strip()
        if not index.isdigit():
            raise ValueError(f"Block {block_no} has invalid index: {index!r}")
        if not TIMESTAMP_RE.match(timestamp):
            raise ValueError(f"Block {block_no} has invalid timestamp: {timestamp!r}")
        cues.append(Cue(index=index, timestamp=timestamp, text_lines=lines[2:]))

    return cues


def default_output_path(input_path: Path) -> Path:
    name = input_path.name
    if name.endswith(".wav.srt"):
        return input_path.with_name(name[:-8] + ".srt")
    if name.endswith(".mp3.srt"):
        return input_path.with_name(name[:-8] + ".srt")
    if name.endswith(".m4a.srt"):
        return input_path.with_name(name[:-8] + ".srt")
    if name.endswith(".mp4.srt"):
        return input_path.with_name(name[:-8] + ".srt")
    if name.endswith(".srt"):
        return input_path.with_name(name[:-4] + ".zh-Hant.en.srt")
    return input_path.with_suffix(input_path.suffix + ".zh-Hant.en.srt")


def write_bilingual(cues: list[Cue], translations: dict[str, str], output_path: Path) -> None:
    blocks: list[str] = []
    missing: list[str] = []

    for cue in cues:
        chinese = translations.get(cue.index, "").strip()
        if not chinese:
            missing.append(cue.index)
            chinese = "[待翻譯]"
        text_lines = [chinese, *cue.text_lines]
        blocks.append("\n".join([cue.index, cue.timestamp, *text_lines]))

    output_path.write_text("\n\n".join(blocks) + "\n", encoding="utf-8")

    if missing:
        print(f"warning: missing translations for cue(s): {', '.join(missing)}", file=sys.stderr)


def dump_json(cues: list[Cue], output_path: Path) -> None:
    payload = [{"index": cue.index, "timestamp": cue.timestamp, "text": cue.text} for cue in cues]
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_translations(path: Path) -> dict[str, str]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Translations JSON must be an object keyed by subtitle index")
    return {str(key): str(value) for key, value in data.items()}


def validate(path: Path) -> int:
    cues = parse_srt(path)
    problems: list[str] = []

    for cue in cues:
        if len(cue.text_lines) < 2:
            problems.append(f"Cue {cue.index} has fewer than two subtitle text lines")
        if any("\t" in line for line in cue.text_lines):
            problems.append(f"Cue {cue.index} contains a tab character")

    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1

    print(f"OK: {len(cues)} cue(s)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or validate bilingual SRT subtitles.")
    parser.add_argument("input", type=Path, help="Input .srt file")
    parser.add_argument("--dump-json", type=Path, help="Write cue text JSON for translation")
    parser.add_argument("--translations", type=Path, help="JSON object mapping cue index to Chinese text")
    parser.add_argument("--output", type=Path, help="Output bilingual .srt path")
    parser.add_argument("--validate", action="store_true", help="Validate SRT structure and bilingual text lines")
    args = parser.parse_args()

    try:
        if args.validate:
            return validate(args.input)

        cues = parse_srt(args.input)

        if args.dump_json:
            dump_json(cues, args.dump_json)
            print(f"Wrote {len(cues)} cue(s) to {args.dump_json}")
            return 0

        if not args.translations:
            parser.error("provide --dump-json, --translations, or --validate")

        translations = load_translations(args.translations)
        output = args.output or default_output_path(args.input)
        write_bilingual(cues, translations, output)
        print(f"Wrote {len(cues)} cue(s) to {output}")
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
