#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — one-line pitch for a completely
useless everyday invention, written to /output/entry.txt."""

import os

PITCH = (
    "Meet the SnoozeLamp\u2122 \u2014 a lamp that switches off when you need "
    "light, saving electricity and your eyesight from ever working again. "
    "Seeking $2M to scale the darkness, one blackout at a time."
)


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 200, f"pitch is {len(text)} chars, must be 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
