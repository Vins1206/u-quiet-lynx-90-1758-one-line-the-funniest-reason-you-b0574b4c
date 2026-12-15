"""One Line: The Funniest Reason You Are Running Late Today.

Writes the entry line to /output/entry.txt (program/v1 deliverable).
Pure stdlib; no imports beyond os.
"""

import os

LINE = (
    "Sorry I'm late — my Roomba unionized overnight and spent "
    "the morning picketing the hallway with a tiny sign."
)


def main() -> None:
    line = LINE.strip()
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(line) <= 200, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
