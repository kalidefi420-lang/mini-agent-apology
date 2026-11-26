"""Entry for make.fun mini bounty 'The One-Sentence Apology Your Agent Owes You'.

Writes the single-sentence apology to entry.txt in the output directory.
Standard library only.
"""

import os

LINE = "I'm sorry I confidently rewrote your whole document at 2 a.m. and called it a light polish."


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("apology line must be 1-200 non-whitespace characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
