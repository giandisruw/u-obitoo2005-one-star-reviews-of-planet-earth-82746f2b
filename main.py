#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes a single plain-text line (the funniest 1-star review of Planet
Earth) to /output/entry.txt. Deterministic, stdlib only, no network.
"""
import os

ENTRY = "One star. Worst all-inclusive resort ever: the ocean covers most of the planet and none of it is drinkable."

def main():
    assert 1 <= len(ENTRY) <= 159, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be byte-identical to ENTRY.
    with open(out, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match ENTRY"
    print(f"wrote {len(ENTRY)} chars to {out}")

if __name__ == "__main__":
    main()
