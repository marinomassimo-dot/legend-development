import math
import sys

pdb = sys.argv[1]
at = {}
for l in open(pdb):
    if l.startswith("ATOM"):
        r = int(l[22:26]); n = l[12:16].strip(); x = tuple(float(l[i:i + 8]) for i in (30, 38, 46))
        at.setdefault(r, {})[n] = x
BB = {"N", "CA", "C", "O"}


def mind(r1, r2, sc1=False, sc2=False):
    best = (99, None)
    for n1, a in at[r1].items():
        if sc1 and n1 in BB:
            continue
        for n2, b in at[r2].items():
            if sc2 and n2 in BB:
                continue
            dd = math.dist(a, b)
            if dd < best[0]:
                best = (round(dd, 2), (n1, n2))
    return best


print("Y33 sidechain - R25 any atom:", mind(33, 25, True, False))
print("Y33 sidechain - W44 any atom:", mind(33, 44, True, False))
print("Y33 sidechain - R25 sidechain:", mind(33, 25, True, True))
print("Y33 sidechain - W44 sidechain:", mind(33, 44, True, True))
for t in (281, 293, 297):
    print("Q230 sidechain - triad residue", t, mind(230, t, True, False))
print("residues within 4.5 A of Y33 side chain:", [(r, mind(33, r, True, False)[0]) for r in range(1, 70) if r != 33 and mind(33, r, True, False)[0] < 4.5])
