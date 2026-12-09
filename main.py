#!/usr/bin/env python3
"""One sentence: a debugging rule that helps developers and AI coding agents find and fix bugs faster, naming the flaky-state trap and a concrete move

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.
"""
import os
from pathlib import Path

ENTRY = 'When a bug only appears sometimes, freeze one variable at a time — starting with time, randomness, and shared state — until the flake becomes a failure you can reproduce on demand.'


def main():
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise SystemExit("entry must be one line of 1-200 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read back and verify: what landed on disk must be byte-identical
    # to the entry, so a partial or corrupted write fails loudly.
    if target.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("entry.txt on disk does not match the entry")
    print(ENTRY)


if __name__ == "__main__":
    main()
