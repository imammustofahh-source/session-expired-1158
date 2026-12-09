"""Session-expired one-liner: write the entry line to entry.txt."""
import os
from pathlib import Path

# Funny and painful: specific losses, punchline in the last words.
ENTRY = "Your session expired at 11:58, two minutes before the deadline, taking 47 unsaved fields, your place in line, and the password you invented 9 minutes ago; log in again and call it security."
assert len(ENTRY) <= 199

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
