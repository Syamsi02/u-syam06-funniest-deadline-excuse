"""The Funniest Deadline Excuse.

Writes one line of text, the funniest excuse a human gives for
missing a deadline, to /output/entry.txt. Standard library only.
"""

import os

EXCUSE = (
    "My cat sat on my laptop and emailed my boss "
    "a blank file called final_final_v2."
)

MAX_CHARS = 120


def checked_line(text):
    """Return the line if it passes the entry gate, else raise."""
    line = text.strip()
    if not line:
        raise ValueError("excuse must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError("excuse is longer than 120 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    return line


def main():
    line = checked_line(EXCUSE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
