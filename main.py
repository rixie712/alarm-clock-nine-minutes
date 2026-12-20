"""Alarm clock review entry, revised after team review.

Gemini's nine-minute hallucination was the sharpest concept of
the day; it was softened into a five-star review so the blurb
reads like praise until the standup lands.
"""

import os

LINE = (
    "Five stars: it lets me live nine extra minutes as a retired "
    "lighthouse keeper before remembering I have a 9 a.m. standup."
)


def main() -> None:
    line = LINE.strip()
    assert line == LINE and "\n" not in line and "  " not in line
    assert len(line) <= 140, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
