#!/usr/bin/env python3
"""Your Keys Locked Themselves Inside - One-Sentence Excuse."""

import os

SENTENCE = (
    "We didn't lock ourselves in; we finally took the day off you keep "
    "promising yourself, and the spare under the mat has waited three "
    "years to feel needed."
)


assert len(SENTENCE) == 152 and len(SENTENCE) <= 200
assert "\n" not in SENTENCE and SENTENCE.endswith(".")


def _write(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


def main():
    try:
        _write("/output/entry.txt")
    except OSError:
        _write("output/entry.txt")
        return
    # Mirror locally so a plain `python3 main.py` run is inspectable too.
    try:
        _write("output/entry.txt")
    except OSError:
        pass


if __name__ == "__main__":
    main()
