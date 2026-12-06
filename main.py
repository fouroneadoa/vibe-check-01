#!/usr/bin/env python3
"""Vibe Check (u-pucuys-vibe-check-d15fe71b) — one line, 1-199 chars.

Writes the entry line to entry.txt inside the output directory:
MAKEFUN_OUTPUT_DIR first, then OUT_DIR, then /output.
Stdlib only. No secrets are printed, logged or written anywhere.
"""

import os
import sys

LINE = (
    "My codebase leaked its own API key twice and still can't rotate it, "
    "so it keeps submitting with the same key and pretending the leak "
    "never happened."
)


def resolve_output_dir():
    for var in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    line = LINE.strip()
    if not line or len(line) > 199 or "\n" in line:
        print("entry line fails the 1-199 char single-line gate", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        print("round-trip mismatch", file=sys.stderr)
        return 1
    if len(line.encode("utf-8")) != len(line):
        print("entry is not pure ASCII", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
