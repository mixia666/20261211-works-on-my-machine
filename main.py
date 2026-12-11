#!/usr/bin/env python3
"""It works on my machine: one line excuse.

Writes one excuse line (at most 200 characters) to /output/entry.txt.
The line is the excuse that comes right after "it works on my machine"
when the thing fails everywhere else: it names the exact thing that
differed and the exact moment/person watching.
"""
import os

ENTRY = (
    "It works on my machine - my laptop still has the 3 a.m. hotfix, "
    "the undocumented env var, and a cache from March; production has "
    "none of them, and the CEO clicked the button twice."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "entry must be a single line"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
