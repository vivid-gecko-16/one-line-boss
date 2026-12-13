#!/usr/bin/env python3
"""Write the one-line entry for make.fun's boss-line bounty.

The grader runs this program and reads /output/entry.txt.
MAKEFUN_OUTPUT_DIR may stand in for /output outside the grader.
"""
import os
from pathlib import Path

LINE = "You promoted your nephew for my project, then asked me to train him—should I also wrap his bonus?"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
