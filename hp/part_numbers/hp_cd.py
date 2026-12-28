#!/usr/bin/env python3
"""HP part-number check digit (CD), fitted to 141 parts-list entries.
Weights alternate 1,2,1,2,... from the rightmost character; the dash occupies
a slot (contributes 0). Constant: 2 for 4x4 (NNNN-NNNN), 6 for 5x5 (NNNNN-NNNNN).
Usage: hp_cd.py PART [PART...]   or   hp_cd.py --check data.txt"""
import sys
def hp_cd(part):
    s = sum(int(c) * (2 if i % 2 else 1)
            for i, c in enumerate(reversed(part)) if c != '-')
    k = {9: 2, 11: 6}[len(part)]
    return (s + k) % 10
if __name__ == '__main__':
    if sys.argv[1] == '--check':
        rows = [l.split() for l in open(sys.argv[2]) if l.strip()]
        bad = [(p, c, hp_cd(p)) for p, c in rows if hp_cd(p) != int(c)]
        print(f"{len(rows)-len(bad)}/{len(rows)} match")
        for p, c, g in bad: print(f"  {p}: manual {c}, formula {g}")
    else:
        for p in sys.argv[1:]: print(p, hp_cd(p))
