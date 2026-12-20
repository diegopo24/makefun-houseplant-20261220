import os
from pathlib import Path

entry = "I grew one last leaf to see if you'd notice, and you dusted it."
if not entry.strip() or len(entry) > 200 or len(entry.splitlines()) != 1:
    raise ValueError("Expected one short line")
out = Path(os.environ.get("OUTPUT_DIR") or "/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(entry + "\n", encoding="utf-8")
