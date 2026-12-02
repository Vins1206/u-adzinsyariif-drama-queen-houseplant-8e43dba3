"""Drama Queen Houseplant - make.fun entry.

Writes one dramatic line in the voice of a neglected houseplant to
/output/entry.txt (the grader's path), falling back to ./output/entry.txt
for local runs. Pure stdlib, deterministic: the same line every run.

The line is 112 characters, inside the gate's 1-140 range, and was picked
as the rubric winner of 10 drafted candidates: the neglect is an active
betrayal (the succulent got watered instead), not passive thirst.
"""

import os
from pathlib import Path

ENTRY = (
    "You watered the succulent. The SUCCULENT. "
    "I have been standing here in a puddle of my own dignity since Tuesday."
)


def main() -> None:
    out = Path("/output/entry.txt")
    if not out.parent.exists():
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
