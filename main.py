"""
One line for make.fun: The Funniest One-Line Excuse for Being Late.

Writes exactly one line (no trailing newline) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Output is exactly 81 characters, within the 120-character limit.
Deterministic: no clock, no randomness, no network, no input files.
"""

import os
import stat

LINE = "I left early, then sat in the car rehearsing 'sorry I'm late' until it came true."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
