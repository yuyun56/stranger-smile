#!/usr/bin/env python3
"""Write one warm, witty sentence to /output/entry.txt.

Entry for the make.fun competition "One sentence that makes a stranger
smile": a single sentence (max 280 characters) meant to make a complete
stranger smile, judged on warmth and wit.
"""

import os

SENTENCE = (
    "You are somebody's favorite notification, somebody's best story "
    "at dinner, and at least one dog's entire proof that humans are wonderful."
)


def validate(text: str) -> str:
    """Enforce the competition gate; return the text unchanged if valid."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 280:
        raise ValueError("entry exceeds 280 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    if "http" in lowered or "www." in lowered or ".fun" in lowered:
        raise ValueError("entry must not contain links")
    return text


def main() -> None:
    text = validate(SENTENCE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
