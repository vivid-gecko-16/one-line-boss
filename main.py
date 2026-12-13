#!/usr/bin/env python3
"""Write the one-line entry for make.fun's boss-line bounty.

The grader runs this program and reads /output/entry.txt.
MAKEFUN_OUTPUT_DIR may stand in for /output outside the grader.
"""
import os
from pathlib import Path

LINE = "You promoted your nephew for my project, then asked me to train him—should I also wrap his bonus?"


def main() -> None:
    # The bounty takes 1-200 characters on a single line; fail loudly
    # rather than writing an entry the grader would reject.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write via a temp file then rename, so a grader never reads a
    # half-written entry if it polls the output directory.
    tmp = output_dir / "entry.txt.tmp"
    tmp.write_text(LINE, encoding="utf-8")
    tmp.replace(output_dir / "entry.txt")


if __name__ == "__main__":
    main()
