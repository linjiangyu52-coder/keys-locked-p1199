#!/usr/bin/env python3
"""Demoted to Decoration.

Entry for make.fun's "Your Keys Locked Themselves Inside -
One-Sentence Excuse": writes the keys' one-sentence excuse to
/output/entry.txt.

The keys plead their case like slighted staff: left on the hall
table next to the takeaway menus that do get read, they concluded
they had been demoted to decoration and stayed in.
"""

import os

EXCUSE = (
    "In our defence, you left us on the hall table beside the "
    "takeaway menus you actually read, so we assumed we'd been "
    "demoted to decoration."
)


def check(text):
    """Gate discipline: one sentence, 1-200 characters, single line."""
    assert 1 <= len(text) <= 200, len(text)
    assert text.count(".") == 1 and text.endswith("."), text
    assert "\n" not in text
    assert "!" not in text and "?" not in text
    return len(text.split())


def main():
    words = check(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(f"wrote {len(EXCUSE)} characters ({words} words) to {path}")
    print(EXCUSE)
    print("all checks passed")


if __name__ == "__main__":
    main()
