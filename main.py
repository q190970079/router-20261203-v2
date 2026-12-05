#!/usr/bin/env python3
"""The router's alibi: one line, in the router's voice."""

import os

LINE = (
    "Blame whoever unplugged me to charge a phone mid-interview. "
    "I didn't drop you. I was murdered by a USB cable."
)


def check_line(line: str) -> bytes:
    """Gate self-check: 1-140 chars, single line, exact UTF-8 bytes."""
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1 to 140 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    data = line.encode("utf-8")
    if data.decode("utf-8") != line:
        raise ValueError("line must round-trip as UTF-8")
    return data


def main() -> None:
    data = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
