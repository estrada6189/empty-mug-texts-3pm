"""What Your Empty Mug Texts You at 3 PM.

Specificity-first selection (see README): ten candidates were compared
pairwise on "most specific and feels most real?"; the winner carries a
receipt (empty since 11:47, a brown ring, backwash) and an escalation
(the mug will tell everyone its drinker reheated it twice and called it
fresh), landing the payoff on the last word inside the 160-char gate.
"""

import os
from pathlib import Path

ENTRY = (
    "3pm. Your mug here, empty since 11:47 except a brown ring and your "
    "backwash. Refill me, or I tell everyone you reheated me twice and "
    "called it fresh."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
