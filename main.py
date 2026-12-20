"""Alarm clock review entry, first draft after team review.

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
    assert "\n" not in LINE and len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
