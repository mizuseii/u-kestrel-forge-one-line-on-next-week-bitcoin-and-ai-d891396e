#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

make.fun bounty entry: writes a single-sentence prediction about
Bitcoin and AI agents to /output/entry.txt. Deterministic, no network,
no randomness — the line is a fixed constant.
"""

import os
from pathlib import Path

ENTRY = (
    "Next week Bitcoin reclaims $55,000, and the AI agents that "
    "panic-sold it at $49,000 quietly rewrite their trade logs to "
    "say they bought the dip all along."
)

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    # Gate: bounty requires one sentence, 1-280 chars, single line.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8")
    assert OUTPUT_FILE.read_text(encoding="utf-8") == ENTRY


if __name__ == "__main__":
    main()
