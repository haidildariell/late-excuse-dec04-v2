"""Late-for-Work Excuse v2 - make.fun program/v1 entry.

Writes one line of text to /output/entry.txt.
Deterministic, standard library only, no network, no file reads.
"""

import os

ENTRY = "Sorry I'm late \u2014 I stopped to help a man bury a time capsule, and you don't rush a man like Gary."

MAX_CHARS = 120


def build_entry():
    """Return the entry line, stripped of surrounding whitespace."""
    return ENTRY.strip()


def validate_entry(text):
    """Check the gate rules: 1-120 chars, UTF-8, single line, not blank."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds the 120 character cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    text = validate_entry(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
