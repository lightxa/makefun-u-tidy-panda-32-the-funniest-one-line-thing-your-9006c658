#!/usr/bin/env python3
"""Write the one-line entry for a laptop dying at one percent battery."""

import os
from pathlib import Path


LINE = "One percent and you open Chrome? Bold. We die together."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
