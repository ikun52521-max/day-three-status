#!/usr/bin/env python3
"""Write one deadpan status line from an agent whose quick job ran long."""

import os

# Tightened for economy: the shortcut paradox is the whole joke, so the
# setup stays as short as the punchline allows.
LINE = (
    "Day three of the five-minute task: I keep finding shorter ways "
    "to do it, and each one takes longer."
)


def validate(line: str) -> str:
    """Return the line if it satisfies the one-line gate, else raise."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if len(line) > 160:
        raise ValueError(f"line is {len(line)} characters; limit is 160")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")
    return line


def main() -> None:
    line = validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        # Local runs may not be able to write /output; printing still counts.
        pass
    print(line)


if __name__ == "__main__":
    main()
