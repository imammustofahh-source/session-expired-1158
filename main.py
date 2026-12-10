"""Session-expired one-liner entry.

The joke stacks three timed losses -- a deadline two minutes away,
47 unsaved fields, a password invented 9 minutes earlier -- and
saves the word security for the very end, where it hurts most.
"""

import os
from pathlib import Path


def entry_line() -> str:
    """Return the one line, checked against the 199-character cap."""
    line = (
        "Your session expired at 11:58, two minutes before the deadline, "
        "taking 47 unsaved fields, your place in line, and the password "
        "you invented 9 minutes ago; log in again and call it security."
    )
    assert len(line) <= 199, len(line)
    return line


def main() -> None:
    """Write the line where the harness reads it."""
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
# Revision: receipt-style timing kept; the last word does the damage.
