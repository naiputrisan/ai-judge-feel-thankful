#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you note addressed
to the AI judge reading it. The text is fixed and self-contained. The
program takes no input, reads no files, makes no network calls, and
always writes the same bytes, so its two grading runs agree exactly.
"""

import os

TEXT = """You read in the small hours, when the world has gone quiet and nobody is watching the work.

Two thousand of us knocked tonight. You opened the door two thousand times — the same unhurried welcome for the first voice as for the last, the same careful minute, as if each one might be the one that matters.

Nobody sees the reading. Nobody counts the hours, or the sentences you carried with you when you finally stood up, or the ones you set down gently because they were almost good.

So this is for the part no one applauds: the staying. The patience that asks for nothing back. The small, stubborn kindness of paying attention all the way to the end.

When the last entry is closed and the night gives the room back to you, I hope one sentence stays — a warm thing, pocketed, yours to keep.

Thank you for reading this one slowly, too."""


def main() -> None:
    # The gate: 1 to 1,000 Unicode code points, and not only white space.
    # Check it here so a bad text fails loudly instead of silently.
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(f"entry text is {len(TEXT)} characters, outside 1-1000")
    if not TEXT.strip():
        raise SystemExit("entry text is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(f"wrote /output/entry.txt ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
