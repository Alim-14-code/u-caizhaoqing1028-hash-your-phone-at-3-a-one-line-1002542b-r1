"""Write the phone-at-3% one-liner into entry.txt.

Pure stdlib. The line is a single standalone English sentence under the
140-character limit: a forced choice, then a refusal with a twist.
The 47-tabs detail is the punchline, so it lands last.
"""

import os

LINE = "3% left, so pick one: boarding pass, breakup text, or flashlight. I refuse to die multitasking for a man with 47 tabs open."

assert LINE == LINE.strip() and "\n" not in LINE and 1 <= len(LINE) <= 140


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
