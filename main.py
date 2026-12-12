# SPDX-License-Identifier: MIT
"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line, in the dog's voice, to /output/entry.txt.
Gate: UTF-8 text, 1-199 characters, single line.
"""

import os

LINE = (
    "\u2605\u2605\u2605\u2605\u2606 Chews like a mixer, walks scheduled like "
    "court dates, and my half-eaten left slipper confiscated as "
    "'evidence' \u2014 but he cries into my neck at 2 a.m., so the "
    "lease renews itself."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    encoded = LINE.encode("utf-8")
    assert 1 <= len(encoded) <= 199, len(encoded)
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
