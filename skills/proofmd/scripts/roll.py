"""Roll which candidate ProofMD builds, so the agent cannot always pick its favourite.

Usage:
    python <skill folder>/scripts/roll.py --scope direction --count 7
    python <skill folder>/scripts/roll.py --scope structure --count 6

direction: prints one assigned index (1-based) and, if references/worlds.md
exists, two challenger worlds dealt from it.
structure: prints three dealt indices, the first one leads.
"""

import argparse
import random
import re
import sys
from pathlib import Path

WORLDS_FILE = Path(__file__).resolve().parent.parent / "references" / "worlds.md"


def load_worlds():
    """Each world in worlds.md starts with a '## ' heading."""
    if not WORLDS_FILE.exists():
        return []
    text = WORLDS_FILE.read_text(encoding="utf-8")
    parts = re.split(r"^## ", text, flags=re.MULTILINE)[1:]
    return ["## " + p.strip() for p in parts if p.strip()]


def main():
    parser = argparse.ArgumentParser(description="ProofMD design roll")
    parser.add_argument("--scope", choices=["direction", "structure"], required=True)
    parser.add_argument("--count", type=int, required=True, help="how many candidates you listed")
    args = parser.parse_args()

    if args.scope == "direction" and args.count < 2:
        sys.exit("List at least 2 directions before rolling.")
    if args.scope == "structure" and args.count < 3:
        sys.exit("List at least 3 structures before rolling.")

    rng = random.SystemRandom()

    if args.scope == "direction":
        print(f"ASSIGNED INDEX: {rng.randint(1, args.count)}")
        print("Build that direction from your ranked list. Do not substitute your favourite.")
        worlds = load_worlds()
        if worlds:
            print("\nCHALLENGERS (fuse, judge, give a verdict; see design-new-world.md step 4):\n")
            for world in rng.sample(worlds, min(2, len(worlds))):
                print(world + "\n")
        else:
            print("No references/worlds.md: no challengers this roll.")
    else:
        dealt = rng.sample(range(1, args.count + 1), 3)
        print(f"DEALT INDICES: {', '.join(map(str, dealt))} (index {dealt[0]} leads)")
        print("Present these three structures with equal weight. Do not swap in others.")


if __name__ == "__main__":
    main()