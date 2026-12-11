"""Write the Letter a Friend Needs After Their First Crypto Mistake. Writes one entry line to /output/entry.txt."""
import os
LINE = "Dear friend, I know that sting — the trade is gone, the money is gone, and the worst part is the voice saying you should have known better. You didn't lose because you're stupid; you lost because you bet more than you could afford to learn with. That's the lesson, and it's the only one that matters: never risk money you need for rent on a coin you met yesterday. Keep the receipt, keep the lesson, keep going — everyone who lasts in this market has a story exactly like yours, they just stopped telling it as a failure. You're still early, and you're still here. That's enough for today."
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 700, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
