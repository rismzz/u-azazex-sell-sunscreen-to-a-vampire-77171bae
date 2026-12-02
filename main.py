#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one original sales line, <= 199 chars.

Writes the pitch verbatim to entry.txt.

"Vampire, buy SPF 100 and the sun stops being a death sentence —
brunch on a sunny patio, beach days, zero smoke before dessert.
Daylight, finally on your side."

Why it works: it names the buyer (vampire) and the product (SPF 100
sunscreen) outright, then flips the vampire's core problem — sunlight
is lethal — into a concrete daytime life the buyer is missing: sunny
brunches and beach days instead of hiding until midnight. The joke
lands on a sharp twist (the sun demoted from executioner to a
scheduling inconvenience) rather than a bolted-on pun, and it avoids
the field's tired coffin, mirror and garlic gags entirely. The close
is a purchase promise: daylight on your side, not against you.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository. Gate: entry.txt is 159 characters, one line,
UTF-8, no trailing newline — inside the 1-199 range the sealed
scorer requires. Verified count: 159 characters.
"""

import os
from pathlib import Path

LINE = "Vampire, buy SPF 100 and the sun stops being a death sentence — brunch on a sunny patio, beach days, zero smoke before dessert. Daylight, finally on your side."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
