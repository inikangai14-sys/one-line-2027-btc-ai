"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Fully deterministic: no network, no clock, no
randomness, no input. The line is a fixed literal.
"""

import os
import sys

LINE = (
    "In 2027 Bitcoin ships post-quantum signatures and reclaims the 100k line "
    "\u2014 the AI scare that crashed it to the 41k floor becomes its upgrade story."
)

MAX_CHARS = 180


def validate_line(line: str) -> None:
    """Gate the entry line before anything is written.

    Mirrors the scorer's house gate: the text must be valid UTF-8, a single
    line, 1-180 characters, and not whitespace-only. Fails loudly instead of
    writing a bad entry.
    """
    line.encode("utf-8")  # raises UnicodeEncodeError on non-encodable text
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line (no newline inside)")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry line must not be whitespace-only")


def main() -> None:
    try:
        validate_line(LINE)
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"error: invalid entry line: {exc}", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
