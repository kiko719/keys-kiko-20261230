#!/usr/bin/env python3
"""Your Keys Locked Themselves Inside - One-Sentence Excuse."""

import os

SENTENCE = (
    "We finally took the day off you keep promising yourself: door locked "
    "from the inside, and our little 'closed' sign hanging on the hook "
    "where your hand always reaches first."
)


def _validate(sentence):
    """One sentence only: 172 chars, no newline, single final period."""
    assert len(sentence) == 172 and len(sentence) <= 200
    assert "\n" not in sentence and sentence == sentence.strip()
    assert sentence.endswith(".") and sentence.count(".") == 1
    assert "!" not in sentence and "?" not in sentence


_validate(SENTENCE)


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
