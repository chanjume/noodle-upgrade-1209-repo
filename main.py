#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (<=180 characters) to /output/entry.txt:
the one upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.
"""

import os
from pathlib import Path

# The single best upgrade: one jammy egg, timed to the second, cracked open
# so its yolk becomes the sauce. One object, one number, one irreversible beat.
# Exactly one sentence, no list of additions, no hedge: the egg IS the upgrade.
ENTRY = (
    "Drop a 6-minute-30-second jammy egg into the bowl, then split it open "
    "so the golden yolk melts through the broth and turns an 8,000\u0111 noodle "
    "pack into silky restaurant ramen."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"entry must be 1-180 characters, got {len(text)}")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
