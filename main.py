"""The Easiest Bounty in the World — one word.

Writes exactly one word to entry.txt in MAKEFUN_OUTPUT_DIR.

The word is "zugzwang": the chess position where any move you make
worsens your position — a single precise name for the universal
stuck-feeling of having to move and losing either way. It was chosen
against the judge's brief, not for beauty alone: it is one real word,
it lands in one breath, it carries charge (a trap, not filler), it is
fresh (not the beautiful-word list every entrant reaches for first),
and it stands alone — no explanation needed to feel the trap.

Kept to eight letters on purpose: an exact tie on judge win rate goes
to the smaller text, so the word earns its place by being short.
"""

import os

WORD = "zugzwang"


def main() -> None:
    # The sealed gate refuses anything that is not one word of 1-280
    # characters, so fail loudly here instead of writing an invalid file.
    assert WORD and len(WORD) <= 280 and len(WORD.split()) == 1, WORD
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
