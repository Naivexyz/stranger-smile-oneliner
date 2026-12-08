#!/usr/bin/env python3
"""One sentence that makes a stranger smile. Writes exactly one line
(<= 280 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network.
"""
import os
import sys

LINE = (
    "You look like someone whose plants are thriving, whose coffee order is "
    "memorized somewhere, and whose day is about to get noticeably better - "
    "starting now."
)
MAX_CHARS = 280


def validate(line):
    """Self-check: non-empty, exactly one sentence, single line, within the
    char limit, no links, no wallet addresses. Returns an error string or None."""
    if not line:
        return "empty line"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, exceeds {MAX_CHARS}"
    if "\n" in line:
        return "line must be a single line"
    if line.count(".") != 1:
        return "must be exactly one sentence"
    if "http" in line or "0x" in line:
        return "no links or wallet addresses allowed"
    return None


def main():
    line = LINE.strip()
    err = validate(line)
    if err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
