#!/usr/bin/env python3
"""Write the one-line 3 A.M. cat text entry.

The cat is a tiny administrator: the joke is the formal memo voice
applied to a trivial, self-approved laptop occupation.
"""

import os
from pathlib import Path

ENTRY = (
    "memo, 3:07 a.m.: i have approved my own request to sit on your "
    "laptop. your objection was received and shredded."
)


def main() -> None:
    # Gate guard: exactly one non-empty line, at most 120 characters.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
