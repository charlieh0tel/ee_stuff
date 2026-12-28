#!/usr/bin/env python3
"""HP part-number check digit (CD), fitted to 141 parts-list entries.

Weights alternate 1, 2, 1, 2, ... from the rightmost character; the dash
occupies a slot but contributes 0.  The constant is 2 for 4x4 part numbers
(NNNN-NNNN) and 6 for 5x5 (NNNNN-NNNNN).

Usage:
    hp_cd.py PART [PART ...]
    hp_cd.py --check data.txt
"""

import sys

# Constant added to the weighted sum, keyed by part-number length.
CONSTANTS = {
    9: 2,  # 4x4: NNNN-NNNN
    11: 6,  # 5x5: NNNNN-NNNNN
}


def hp_cd(part):
    """Return the check digit for an HP part number such as '0160-3324'."""
    total = sum(
        int(c) * (2 if i % 2 else 1)
        for i, c in enumerate(reversed(part))
        if c != "-"
    )
    return (total + CONSTANTS[len(part)]) % 10


def check(path):
    """Check the formula against a file of 'PART CD' lines."""
    with open(path) as f:
        rows = [line.split() for line in f if line.strip()]
    bad = [(part, cd, hp_cd(part)) for part, cd in rows if hp_cd(part) != int(cd)]
    print(f"{len(rows) - len(bad)}/{len(rows)} match")
    for part, cd, computed in bad:
        print(f"  {part}: manual {cd}, formula {computed}")


def main():
    if sys.argv[1] == "--check":
        check(sys.argv[2])
    else:
        for part in sys.argv[1:]:
            print(part, hp_cd(part))


if __name__ == "__main__":
    main()
