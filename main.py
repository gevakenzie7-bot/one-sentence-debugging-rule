#!/usr/bin/env python3
"""The One-Sentence Debugging Rule entry.

Writes one debugging rule to /output/entry.txt (or $ENTRY_OUTPUT).
Python 3.13 stdlib only, no network.
"""

import os
import sys

RULE = (
    "When a bug only appears on the second run, the first run left "
    "state behind \u2014 delete the cache, the temp files, and the "
    "database, then rerun before touching a line of code."
)


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = RULE
    # Gate: 1-200 chars, exactly one sentence, not only whitespace.
    if not (1 <= len(text) <= 200):
        print(f"rule is {len(text)} chars, must be 1-200", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.strip().endswith("."):
        print("rule must be exactly one sentence", file=sys.stderr)
        return 1
    if not text.strip():
        print("rule must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
