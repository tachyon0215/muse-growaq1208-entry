#!/usr/bin/env python3
"""Write the entry text to entry.txt (revised version).

Revision pass: added a no-surrounding-whitespace guard so the sealed gate
sees exactly the intended characters, and re-read the sentence against the
judge brief - one buildable change to the badge and check-in flow, with the
cause stated in the same sentence: a visible gap for a missed day and a
finished picture as the reason to return and mint.
"""
import os
from pathlib import Path

# The sealed entry sentence: one line, exactly as submitted to the judge.
TEXT_BODY = 'Make each daily check-in earn one piece of a seven-day badge puzzle that can only be minted when all seven pieces are collected, so a missed day leaves a visible gap and finishing the picture gives users a reason to return daily.'
TEXT = TEXT_BODY + "\n"
MAX_CHARS = 240


def main() -> None:
    if TEXT_BODY != TEXT_BODY.strip():
        raise ValueError("entry has surrounding whitespace")
    if not (1 <= len(TEXT_BODY) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write as raw UTF-8 bytes so the trailing newline is preserved exactly.
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
