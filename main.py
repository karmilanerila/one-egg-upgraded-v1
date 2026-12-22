#!/usr/bin/env python3
"""Write the one-egg breakfast upgrade to /output/entry.txt."""

import os

LINE = (
    "Fry one egg in chili crisp until the edges lace and crisp, yolk "
    "still runny: spoon the hot chili oil over top and eat it "
    "straight off the toast it anoints."
)


def main() -> None:
    # Official gate: UTF-8, 1-199 chars, brief asks under 180.
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
