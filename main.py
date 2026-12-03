#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off: write the 156-char joke to entry.txt."""
import os

LINE = "The office time-tracker flagged Dave for idle hands, so he now types 9,000 words a day, all of them his resignation letter, one furious keystroke at a time."

def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
