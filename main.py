"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence about everyday life to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Standard library only. Fully deterministic: the same bytes every run.
"""

import os

LINE = "Nobody likes small talk; we only do it because silence feels ruder."
# One sentence, 67 characters, one period: the whole entry.


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
