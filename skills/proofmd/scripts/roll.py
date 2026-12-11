"""Roll which candidates ProofMD builds, so the agent cannot always pick its favourite.

Usage:
    python <skill folder>/scripts/roll.py --scope combo --directions 7 --skeletons K1,K2,K4,K5,K9
    python <skill folder>/scripts/roll.py --scope combo --directions 7 --mode persuade --drop K3,K5
    python <skill folder>/scripts/roll.py --scope direction --count 7
    python <skill folder>/scripts/roll.py --scope structure --count 6

combo: deals seven combos. Each pairs a direction (by index in your ranked
list, each used once, in random order) with a skeleton (by ID from
references/skeletons.md; each skeleton is used once before any repeats), plus
a spare skeleton when one is left over. Draft skeletons are marked [Draft].
If references/worlds.md exists, also deals two challenger worlds.
direction: prints one assigned index (1-based) and challengers, as above.
structure: prints three dealt indices, the first one leads (design-update.md).
"""

import argparse
import random
import re
import sys
from pathlib import Path

REFERENCES = Path(__file__).resolve().parent.parent / "references"
WORLDS_FILE = REFERENCES / "worlds.md"
SKELETONS_FILE = REFERENCES / "skeletons.md"


def load_worlds():
    """Each world in worlds.md starts with a '## ' heading."""
    if not WORLDS_FILE.exists():
        return []
    text = WORLDS_FILE.read_text(encoding="utf-8")
    parts = re.split(r"^## ", text, flags=re.MULTILINE)[1:]
    return ["## " + p.strip() for p in parts if p.strip()]


def load_skeletons():
    """Return {id: (name, status)} for each '### K<n>. Name' entry in skeletons.md."""
    if not SKELETONS_FILE.exists():
        sys.exit(f"Missing {SKELETONS_FILE}.")
    text = SKELETONS_FILE.read_text(encoding="utf-8")
    skeletons = {}
    for block in re.split(r"^### (?=K\d+\.)", text, flags=re.MULTILINE)[1:]:  # sketches contain ### lines too
        head = re.match(r"(K\d+)\.\s*(.+)", block)
        if not head:
            continue
        status = re.search(r"\*\*Status:\*\*\s*(\w+)", block)
        fits = re.search(r"\*\*Fits:\*\*\s*(.+)", block)
        skeletons[head.group(1)] = (head.group(2).strip(), status.group(1) if status else "Draft",
                                    fits.group(1).lower() if fits else "")
    return skeletons


def print_challengers(rng):
    worlds = load_worlds()
    if worlds:
        print("\nCHALLENGERS (fuse, judge, give a verdict; see design-new-world.md step 4):\n")
        for world in rng.sample(worlds, min(2, len(worlds))):
            print(world + "\n")
    else:
        print("\nNo references/worlds.md: no challengers this roll.")


def deal_skeletons(pool, n, rng):
    """Deal n skeletons, each used once before any repeats, no two neighbours the same."""
    dealt = []
    while len(dealt) < n:
        batch = pool[:]
        rng.shuffle(batch)
        if dealt and len(batch) > 1 and batch[0] == dealt[-1]:
            batch.append(batch.pop(0))
        dealt.extend(batch)
    return dealt[:n]


def roll_combo(args, rng):
    pairs = args.combos
    min_skeletons = 3
    if args.directions < pairs:
        sys.exit(f"List at least {pairs} directions before rolling.")

    library = load_skeletons()
    if args.skeletons:
        wanted = [s.strip().upper() for s in args.skeletons.split(",") if s.strip()]
        unknown = [s for s in wanted if s not in library]
        if unknown:
            sys.exit(f"Not in skeletons.md: {', '.join(unknown)}")
        pool = list(dict.fromkeys(wanted))
    else:
        pool = list(library)
        if args.mode:
            def fits(line):  # the modes are the first sentence of the Fits line: "Persuade, Read. Medium..."
                modes = line.split(".")[0]
                return "all modes" in modes or re.search(rf"\b{args.mode}\b", modes) is not None
            pool = [k for k in pool if fits(library[k][2])]
        drop = [s.strip().upper() for s in (args.drop or "").split(",") if s.strip()]
        pool = [k for k in pool if k not in drop]
        print(f"Skeletons that fit mode '{args.mode or 'any'}'"
              + (f", minus {', '.join(drop)} (evidence too thin)" if drop else "") + f": {', '.join(pool)}")

    if len(pool) < min_skeletons:
        sys.exit(f"List at least {min_skeletons} skeletons before rolling.")

    directions = rng.sample(range(1, args.directions + 1), pairs)
    skeletons = deal_skeletons(pool, pairs, rng)
    unused = [s for s in pool if s not in skeletons]

    for n, (d, s) in enumerate(zip(directions, skeletons), start=1):
        name, status = library[s][:2]
        note = " [Draft]" if status != "Approved" else ""
        print(f"COMBO {n}: direction {d} + {s} {name}{note}")
    if unused:
        s = rng.choice(unused)
        print(f"SPARE SKELETON: {s} {library[s][0]}")
        print("  Use the spare only for a combo whose pair can't be built; say why in one line.")
    else:
        print("No spare: every skeleton is dealt. If a pair can't be built, swap its skeleton")
        print("  with another combo's so both can be built, and say why in one line.")
    print(f"\nBuild and present all {pairs} combos with equal weight, in this order. Do not swap in others.")
    print_challengers(rng)


def main():
    parser = argparse.ArgumentParser(description="ProofMD design roll")
    parser.add_argument("--scope", choices=["combo", "direction", "structure"], required=True)
    parser.add_argument("--count", type=int, help="direction/structure: how many candidates you listed")
    parser.add_argument("--directions", type=int, help="combo: how many directions you listed")
    parser.add_argument("--skeletons", help="combo: skeleton IDs that fit this owner, e.g. K1,K2,K4")
    parser.add_argument("--mode", choices=["persuade", "read", "experience"],
                        help="combo: keep only skeletons whose Fits line names this mode")
    parser.add_argument("--drop", help="combo: skeleton IDs the ledger can't fill, e.g. K3,K5")
    parser.add_argument("--combos", type=int, default=7, help="combo: how many combos to deal (default 7)")
    args = parser.parse_args()

    rng = random.SystemRandom()

    if args.scope == "combo":
        if args.directions is None:
            sys.exit("--scope combo needs --directions.")
        roll_combo(args, rng)
        return

    if args.count is None:
        sys.exit(f"--scope {args.scope} needs --count.")
    if args.scope == "direction" and args.count < 2:
        sys.exit("List at least 2 directions before rolling.")
    if args.scope == "structure" and args.count < 3:
        sys.exit("List at least 3 structures before rolling.")

    if args.scope == "direction":
        print(f"ASSIGNED INDEX: {rng.randint(1, args.count)}")
        print("Build that direction from your ranked list. Do not substitute your favourite.")
        print_challengers(rng)
    else:
        dealt = rng.sample(range(1, args.count + 1), 3)
        print(f"DEALT INDICES: {', '.join(map(str, dealt))} (index {dealt[0]} leads)")
        print("Present these three structures with equal weight. Do not swap in others.")


if __name__ == "__main__":
    main()
