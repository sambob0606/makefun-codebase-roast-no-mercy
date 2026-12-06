# SPDX-License-Identifier: MIT
"""Write one codebase roast to the grader output file."""

from pathlib import Path

ROAST = (
    "This codebase has utils, utils2, and helpers_final_v3, "
    "plus a 2022 TODO holding production up like a folding chair under a piano."
)


def main() -> None:
    if not 1 <= len(ROAST) <= 180:
        raise ValueError("roast must fit the one-line limit")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
