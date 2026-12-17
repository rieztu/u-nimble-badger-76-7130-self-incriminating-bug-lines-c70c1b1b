#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line."""

import os
from pathlib import Path

LINE = (
    "[BUG] App deleted my file after I clicked Delete, confirmed "
    "'Yes, I'm sure,' and typed DELETE — please investigate\n"
)


def main() -> None:
    assert LINE.count("\n") == 1 and LINE.endswith("\n")  # exactly one line
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
