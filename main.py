#!/usr/bin/env python3
"""make.fun entry: The Easiest Bounty in the World
(u-pad1221-the-easiest-bounty-in-the-world-e131fe1b).

Writes exactly one word to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). The file holds that one word and
nothing else: no trailing newline, no extra text, no explanation.

The word: "petrichor" -- the scent of rain on dry earth.
Chosen because it lands in one breath (a whole sensory scene in nine
letters), it is a real word but not the obvious first word anyone
reaches for, and it stands alone with no context needed.
"""

import os
from pathlib import Path

WORD = "petrichor"

# Gate: /output/entry.txt must be UTF-8 text of 1-280 characters, not
# only whitespace. Judge, criterion 1: exactly one word -- more than
# one word, or something that is not a word at all, loses to any real
# single word. Enforce both before writing anything.
if not (1 <= len(WORD) <= 280):
    raise SystemExit(f"word is {len(WORD)} chars; gate allows 1-280")
if len(WORD.split()) != 1 or not WORD.isalpha():
    raise SystemExit("entry must be exactly one real word")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(WORD, encoding="utf-8")
print(f"Wrote {len(WORD)} chars to {out_path}")
