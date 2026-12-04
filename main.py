#!/usr/bin/env python3
"""One-Line Laugh-Off entry.

Writes a single original one-liner to /output/entry.txt.

The program is fully deterministic and self-contained: no network access,
no model calls, no environment secrets, no randomness. It writes the same
text on every run, so the two grading runs agree.
"""

import os

# The line. One joke, whole on its own: the tool built to remember
# passwords forgets, and the punchline turns the lockout back on both of us.
LINE = "My password manager forgot my password, so now we're both locked out of my life."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
