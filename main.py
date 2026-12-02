"""Write a one-line entry in the voice of a neglected houseplant."""

import os
from pathlib import Path

MAX_CHARS = 160
MAX_WORDS = 25
ENTRY = "Darling, three weeks unwatered: I've fainted, dropped leaves as evidence, rehearsed my funeral — and you just watered the plastic plant."


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def validate(text):
    assert text.strip() == text, "entry must not have surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-160 characters"
    assert 1 <= len(text.split()) <= MAX_WORDS, "entry must be at most 25 words"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.endswith((".", "!", "?")), "entry must end with punctuation"
    assert "unwatered" in text, "entry must complain about the neglect"


def main():
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    path.write_bytes(payload)
    assert path.read_bytes() == payload, "read-back mismatch"


if __name__ == "__main__":
    main()
