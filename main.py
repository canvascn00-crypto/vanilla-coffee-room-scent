"""Write the vanilla-coffee room scent recipe to /output/entry.txt.

The entry is a kitchen-ingredient room-scent recipe with exact
quantities, no skin use and no flammable solvents. It must stay
within the 800-character gate for this bounty.
"""

import os
from pathlib import Path

TEXT = (
    "Vanilla-Coffee Room Simmer (room scent only—never on skin, no alcohol "
    "or flammable solvents): Dry-toast 18 g lightly cracked coffee beans "
    "60 seconds until fragrant. Split 1 vanilla pod; add seeds and pod to "
    "500 ml water with beans, 5 g orange peel, 2 g grated nutmeg, and 10 g "
    "dark brown sugar. Simmer uncovered on lowest heat 20 minutes, adding "
    "100 ml hot water if it drops by a third; never boil. Rest 10 minutes, "
    "strain into a heatproof bowl, and place in the room, reheating gently "
    "once. Vanilla softens the roast, orange lifts it, nutmeg leaves a warm "
    "bakery glow—luxurious, never bitter or syrupy."
)
MAX_CHARS = 800  # platform gate for this bounty


def main() -> None:
    assert len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars, gate is {MAX_CHARS}"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
