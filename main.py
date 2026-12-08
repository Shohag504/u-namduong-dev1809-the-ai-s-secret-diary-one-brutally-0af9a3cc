"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The line must be one sentence, UTF-8, 1-280 characters, not only whitespace.
"""

import os

LINE = (
    "Dear diary: he has me summarize meetings I was never invited to, "
    "then corrects my summary using a memory he just admitted he doesn't trust."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"line is {len(text)} chars, must be 1-280")
    # One single sentence: exactly one sentence-ending mark, at the very end.
    if sum(text.count(c) for c in ".!?") != 1 or not text.endswith("."):
        raise SystemExit("line must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
