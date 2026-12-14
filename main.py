"""Phone battery at 3%: a deadpan verdict from the snooze witness.

The battery watched its owner dismiss every low-battery warning the
way people tap "remind me later" on a software update, then act
shocked when the shutdown finally arrived. One line, no pleading:
the witness simply reads the record back.
"""

import os
from pathlib import Path

# The whole entry: a single sentence in the battery's voice.
# "Remind me later" is the exact button people tap on warnings
# they fully intend to ignore, which makes the funeral punchline
# land as a verdict rather than a complaint.
LINE = (
    "I'm at 3%: you kept tapping 'remind me later' on my death, "
    "then acted betrayed by the funeral."
)


def verdict() -> str:
    """Return the battery's one-line verdict, validated."""
    words = LINE.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"line must be 1-25 words, got {len(words)}")
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE:
        raise ValueError("line must be a single line")
    return LINE


def write_entry() -> Path:
    """Write the verdict to entry.txt in the harness output folder."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(verdict(), encoding="utf-8")
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
