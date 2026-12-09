"""Calendar time-zone excuse, berkahmuse.

A calendar that quietly moved the deadline into another time
zone, and an author who decided to believe it.
"""

import os

# The calendar lied first; believing it was the easy part.
EXCUSE = (
    "My calendar moved the deadline to a time zone where it is "
    "still last Thursday, and I chose to believe it."
)


def check_gate(text):
    # Gate: 1-140 chars, one line, one closing period.
    if not 1 <= len(text) <= 140:
        return False
    if text != text.strip() or "\n" in text:
        return False
    return text.endswith(".") and text.count(".") == 1


def emit(text):
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    assert check_gate(EXCUSE), len(EXCUSE)
    emit(EXCUSE)
