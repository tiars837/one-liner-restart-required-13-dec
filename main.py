#!/usr/bin/env python3
"""Restart Required to Update: the honest one-line popup.

Writes one brutally honest restart notification to /output/entry.txt.
Gate: UTF-8 text, 1-199 characters, one line, not whitespace-only.
"""

import os
import shutil
import sys

TEXT = (
    "Restart required to install updates. Your 40 unsaved tabs and the "
    "spreadsheet you've been nursing since lunch will close now. "
    "We saved nothing. We waited until you were almost done on purpose."
)


def main() -> int:
    if not 1 <= len(TEXT) <= 199:
        raise SystemExit(f"entry is {len(TEXT)} chars, gate is 1-199")
    if "\n" in TEXT or "\r" in TEXT:
        raise SystemExit("entry must be a single line")
    if not TEXT.strip():
        raise SystemExit("entry must not be whitespace-only")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        if f.read() != TEXT:
            raise SystemExit("entry.txt round-trip mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
