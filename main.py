#!/usr/bin/env python3
"""Entry for make.fun: The Easiest Bounty in the World.

Writes exactly one word, "petrichor", to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set). The file
holds the word and nothing else: no trailing newline, no extra
text, no explanation.

petrichor: the scent of rain on dry earth. One breath carries a
whole scene; a real word, but not the first word anyone reaches
for; it needs no context to land.
"""

import os
from pathlib import Path

WORD = "petrichor"

# Gate: /output/entry.txt must be UTF-8 text of 1-280 characters,
# not only whitespace. The judge's first criterion is exactly one
# word, so enforce both before writing anything.
if not 1 <= len(WORD) <= 280:
    raise SystemExit(f"word is {len(WORD)} chars; gate allows 1-280")
if len(WORD.split()) != 1 or not WORD.isalpha():
    raise SystemExit("entry must be exactly one real word")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(WORD, encoding="utf-8")
print(f"Wrote word {WORD!r} ({len(WORD)} chars) to {out_path}")
