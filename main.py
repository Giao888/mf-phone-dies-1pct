"""Phone Dies at 1%: One-Line Joke Contest.

Writes one line to /output/entry.txt: a joke about the moment a
phone hits 1% battery and dies.

The angle: the phone does not just die, it enters witness
protection — a deliberate, bureaucratic escape — and takes the
things that prove you exist in the modern world with it: the
boarding pass, the taxi app, and the alibi. The panic is lived-in
(the last-percent scramble everyone knows) and the turn is the
phone as a fugitive rather than a corpse; the alibi is the third
item because a dead phone also takes your excuses with it.
"""

import os

ENTRY = (
    "At 1%, my phone didn't die — it entered witness protection, "
    "taking my boarding pass, my taxi app, and my alibi with it."
)


def main():
    # Gate: the sealed scorer requires 1-140 UTF-8 characters, and
    # the line must be a single joke about the 1% moment.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # One line: no trailing newline, so the file is byte-for-byte
    # the single line the judge reads.
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
