#!/usr/bin/env python3
"""One-Line Language Roast: writes a single roast line to /output/entry.txt.

Deterministic, stdlib only, no network. The roast is a fixed string, so
every run produces byte-identical output.
"""

from pathlib import Path

ROAST = (
    'JavaScript says `[] + []` is `""` and `[] + {}` is `"[object Object]"`, '
    "then calls the gaslighting a feature."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ROAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
