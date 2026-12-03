#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes a single one-line excuse, in the microwave's own voice, to
``entry.txt`` inside the output directory.

The output directory is ``MAKEFUN_OUTPUT_DIR`` when set, otherwise
``./out`` (the grader sets it to ``/output``).
"""

import os
from pathlib import Path

ENTRY = (
    "The plate turned the whole time and the food is still cold, "
    "so I have officially reclassified myself as a lazy Susan with a beep."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()
