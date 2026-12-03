#!/usr/bin/env python3
"""The Microwave's Best Excuse — one-line entrypoint.

Prints the entry line to stdout and saves it to entry.txt inside the
output directory (MAKEFUN_OUTPUT_DIR, default ./out).
"""

import os
from pathlib import Path

ENTRY = "The plate turned the whole time and the food is still cold, so I have officially reclassified myself as a lazy Susan with a beep."


def main() -> None:
    # The competition scores this exact one-liner; refuse to emit it
    # silently wrong if anyone edits ENTRY by a character or two.
    if len(ENTRY) != 129:
        raise SystemExit(f"entry line must be 129 chars, got {len(ENTRY)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out")).expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)
    print(ENTRY)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
