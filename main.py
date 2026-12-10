"""make.fun micro-bounty: The Funniest One-Line Excuse for Being Late.

Writes exactly one line (max 120 characters) to /output/entry.txt.
Python standard library only.
"""

import os

ENTRY = "My alarm offered me 5 more minutes, I countered with 10, and by the time we signed the deal, I was 47 minutes late."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
