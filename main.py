"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one line (at most 200 characters) to /output/entry.txt:
the excuse that comes right after "it works on my machine".
Python standard library only, no dependencies.
"""

import os

LINE = (
    "It works on my machine — my laptop still has SKIP_AUTH=1 from the "
    "hackathon and a three-week-old cache, so at the 9 a.m. demo the CEO "
    "sailed in as admin while prod asked everyone to log in."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
