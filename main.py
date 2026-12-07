"""Write the entry line to /output/entry.txt for make.fun's judged-artifact gate.

The gate reads one UTF-8 text file of 1..180 characters and refuses anything else,
so the only real job here is to keep the text in one place, measure it in Python's
own characters, and fail loudly rather than let the harness score an empty file.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The whole entry. Kept as its own name so the length check and the write can never
# disagree about what is being measured.
#
# Revised against the judge's stated weights: criterion 1 wants a SPECIFIC flaw, not a
# mood. A raw key count is a smell anyone could invent; the dated comment is the detail
# only someone who actually opened the repo would know, so it carries the truth of it.
LINE = (
    "Our .env has 40 keys and one comment reading 'temporary, remove before demo', "
    "dated nine months ago."
)

MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    text = LINE.strip()
    size = len(text)

    if not (MIN_CHARS <= size <= MAX_CHARS):
        print(f"entry rejected locally: {size} chars, need {MIN_CHARS}..{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry rejected locally: blank after stripping", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"

    # newline="" keeps the bytes exactly as written: no platform translation on the
    # way out, so what the gate measures is what was authored.
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    print(f"wrote {size} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
