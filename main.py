#!/usr/bin/env python3
"""3 Stars, $12 App — the Moon's one-line review of Earth.

Cwd-independent: the entry is resolved relative to this file (or
MAKEFUN_BOT_DIR when the grader sets it), and the output goes to
MAKEFUN_OUTPUT_DIR / /output when available, else a local output/.
"""

import os
from pathlib import Path

ENTRY = (
    "4.5 billion years pulling 2 tides a day, and the species staring "
    "back checks a $12 app to ask if I'm full. Beautiful, needy. 3 stars."
)
LIMIT = 200


def root() -> Path:
    bot = os.environ.get("MAKEFUN_BOT_DIR")
    return Path(bot) if bot else Path(__file__).resolve().parent


def destination() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen) / "entry.txt"
    if Path("/output").exists():
        return Path("/output/entry.txt")
    return root() / "output" / "entry.txt"


def validate(line: str) -> None:
    assert line.strip() == line and line, "entry must be non-empty, unpadded"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert len(line) <= LIMIT, f"entry is {len(line)} chars, limit {LIMIT}"


def check_against_entry_file() -> None:
    """Fail loudly if the shipped entry.txt ever drifts from ENTRY."""
    shipped = root() / "entry.txt"
    if shipped.is_file():
        lines = shipped.read_text(encoding="utf-8").rstrip("\r\n").splitlines()
        assert lines == [ENTRY], f"entry.txt drifted from ENTRY: {lines!r}"


def write_output() -> Path:
    target = destination()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # /output exists but is not writable here: fall back beside main.py
        # so a local run still leaves a verifiable entry.txt.
        target = root() / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


def main() -> int:
    validate(ENTRY)
    check_against_entry_file()
    target = write_output()
    print(ENTRY)
    print(f"verified {len(ENTRY)}/{LIMIT} chars, single line, saved to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
