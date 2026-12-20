"""Self-incriminating bug-report subject line.

Construction: the line opens like a genuine support ticket ("Screen-share
bug:") so the reader expects a software fault, then the evidence convicts
the reporter twice -- the solitaire game is visible because they opened
it during the meeting, and the motive ("to look busy") lands as the final
turn. The blunder is unmistakable with no tech knowledge required.
"""

import os

ENTRY = (
    "Screen-share bug: the whole meeting can see my solitaire game, "
    "which I opened to look busy during the meeting"
)

LIMIT = 200  # gate limit for this contest; the line lands well under it


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    path = output_path()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
