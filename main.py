"""One-line excuse from a washing machine that ate one sock.

Candidates considered:
1. "The sock owed me rent." - punchy, but too thin; no concrete petty detail.
2. "I needed a hostage so you would finally clean my filter." - funny motive,
   but the punchline lands early and the sock itself is barely involved.
3. "I ate your left sock because it kept flirting with the dryer lint, and
   frankly, I deserve one secret too." - chosen: first-person machine voice,
   a specific petty grievance (flirting with dryer lint), and the punchline
   ("I deserve one secret too") sits in the back half of the line.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "I ate your left sock because it kept flirting with the dryer lint, "
    "and frankly, I deserve one secret too."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    target.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
