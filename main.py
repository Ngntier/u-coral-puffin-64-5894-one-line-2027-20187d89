"""One Line, 2027 — a single bold prediction about gold in 2027.

The program writes exactly one line of text to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (default /output). It is fully
deterministic: the same line, byte for byte, on every run, with no
network access and no input beyond the standard library.
"""

import os
from pathlib import Path

YEAR = 2027
ASSET = "gold"
TARGET = "$5,000"
PUNCHLINE = "Bitcoiners will call it a stablecoin"

LINE = f"In {YEAR}, {ASSET} will hit {TARGET} and {PUNCHLINE}."


def validate(line: str) -> str:
    """Guard the gate: one sentence, 1-200 chars, UTF-8 clean."""
    assert 1 <= len(line) <= 200, "entry must be 1-200 chars"
    assert line.count(".") == 1 and line.endswith("."), "entry must be one sentence"
    line.encode("utf-8")
    return line


def output_path() -> Path:
    """Resolve where the entry file goes."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(validate(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
