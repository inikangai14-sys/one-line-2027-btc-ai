"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Fully deterministic: no network, no clock, no
randomness, no input. The line is a fixed literal.
"""

import os

LINE = (
    "In 2027 Bitcoin ships post-quantum signatures and reclaims the 100k line "
    "\u2014 the AI scare that crashed it to the 41k floor becomes its upgrade story."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
