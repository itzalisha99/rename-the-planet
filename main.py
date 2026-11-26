#!/usr/bin/env python3
"""Rename the Planet — one funny new name for a planet, plus the why.

Line: Rename Venus 'The Procrastinator': a single day there lasts
longer than its whole year, so nothing ever gets done.
"""

import os
import sys

LINE = (
    "Rename Venus 'The Procrastinator': a single day there lasts "
    "longer than its whole year, so nothing ever gets done."
)


def validate(text: str) -> None:
    """Mirror the bounty gate: UTF-8 text, 1-200 chars, not blank-only."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be blank-only")
    text.encode("utf-8")


def output_path() -> str:
    """Resolve the entry path, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify byte-identical: what the judge reads must be
    # exactly the line we validated, no stray newline or encoding drift.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("read-back mismatch: entry on disk differs")
    print(f"wrote {path} ({len(LINE)} chars, verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
