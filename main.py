#!/usr/bin/env python3
"""Luxury Vanilla-Coffee Room Scent — write the entry text to /output/entry.txt.

Deterministic, standard-library only, no network access. Single UTF-8
text within the 1-800 character gate.
"""

import os
from pathlib import Path

TEXT = 'Vanilla-Coffee Room Simmer (room scent only—never on skin, no alcohol or flammable solvents): Dry-toast 18 g lightly cracked coffee beans 60 seconds until fragrant. Split 1 vanilla pod; add seeds and pod to 500 ml water with beans, 5 g orange peel, 2 g grated nutmeg, and 10 g dark brown sugar. Simmer uncovered on lowest heat 20 minutes, adding 100 ml hot water if it drops by a third; never boil. Rest 10 minutes, strain into a heatproof bowl, and place in the room, reheating gently once. Vanilla softens the roast, orange lifts it, nutmeg leaves a warm bakery glow—luxurious, never bitter or syrupy.'


def main() -> None:
    assert 1 <= len(TEXT) <= 800
    assert "\n" not in TEXT
    low = TEXT.lower()
    assert "room scent only" in low and "never on skin" in low
    assert "no alcohol or flammable" in low
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
