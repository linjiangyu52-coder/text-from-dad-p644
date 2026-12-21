"""Write one short text reply from a dad to his kid.

The reply is a single line, well under the 160-character limit: a
mother's soup, the household's one good container, and a dad's idea
of a proportionate inheritance threat.
"""

import os
from pathlib import Path

LINE = (
    "Your mother sent soup in the good container. Return it washed, "
    "or your inheritance is a rake with a loose handle. Love, Dad"
)
MAX_CHARACTERS = 160
OUTPUT_PATH = Path("/output/entry.txt")


def validated_line() -> str:
    """Return the entry line after checking the contest's gate."""
    line = LINE.strip()
    if not line:
        raise ValueError("the dad text must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the dad text must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"the dad text is {len(line)} characters; "
            f"the limit is {MAX_CHARACTERS}"
        )
    return line


def main() -> None:
    line = validated_line()
    os.makedirs(OUTPUT_PATH.parent, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
