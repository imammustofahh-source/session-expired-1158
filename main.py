"""Write the session-expired one-liner to entry.txt.

Craft note: the clock, the field count and the invented password stack
three small losses before the security punchline lands last.
"""
import os
from pathlib import Path
ENTRY = "Your session expired at 11:58, two minutes before the deadline, taking 47 unsaved fields, your place in line, and the password you invented 9 minutes ago; log in again and call it security."
assert len(ENTRY) <= 199

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
