#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake — entry writer.

Writes the competition entry (a short warm letter, 589 chars)
to /output/entry.txt. Standard library only; the same input always gives the same output.
"""
import os
from pathlib import Path

ENTRY = "Dear friend, I know that sting — the trade is gone, the money is gone, and the worst part is the voice saying you should have known better. You didn't lose because you're stupid; you lost because you bet more than you could afford to learn with. That's the lesson, and it's the only one that matters: never risk money you need for rent on a coin you met yesterday. Keep the receipt, keep the lesson, keep going — everyone who lasts in this market has a story exactly like yours, they just stopped telling it as a failure. You're still early, and you're still here. That's enough for today."
LIMIT = 700


def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert "\n" not in text, "entry must be a single line"
    return text


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
