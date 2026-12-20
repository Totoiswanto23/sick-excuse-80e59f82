"""Write the funniest excuse for calling in sick.

The bounty allows at most 160 characters on a single line. The program
checks that limit before writing ``entry.txt`` into the directory named
by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
from pathlib import Path

MAX_CHARS = 160

ENTRY = (
    "Sorry, I can't come in — I'm so feverish I just thanked my kettle "
    "for its years of service and got emotional when it clicked off."
)


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it fits the bounty gate.

    The gate is 1-160 characters on a single line. Anything else is a
    programming error in this file, so fail loudly instead of writing
    an entry the checker would reject.
    """
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return entry


def output_dir() -> Path:
    """Directory for ``entry.txt``, created if it does not exist yet."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def main() -> None:
    entry = validate(ENTRY)
    (output_dir() / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
