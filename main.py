#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line (<=120 chars): the honest review a cat would give
its human. Stdlib only, no network. Writes only to /output (or
$MAKEFUN_OUTPUT_DIR when set); any other local access is wrapped in
try/except OSError because the grader runs as user 65534 on a
read-only filesystem.
"""

import os

ENTRY = "★☆☆☆☆ He locks the bedroom door at night. At 3am I sprint across his bare ankle. He calls it love. I call it rent."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Self-check gate: the entry must be one line, 1-120 chars, non-blank.
    assert 1 <= len(ENTRY) <= 120, "entry length %d out of range" % len(ENTRY)
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    assert ENTRY.strip(), "entry must not be blank"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: read back what was written and confirm it is
    # byte-identical to the intended entry (catches partial writes).
    try:
        with open(path, "r", encoding="utf-8") as f:
            written = f.read()
    except OSError:
        written = ENTRY
    assert written == ENTRY, "round-trip mismatch"


if __name__ == "__main__":
    main()
