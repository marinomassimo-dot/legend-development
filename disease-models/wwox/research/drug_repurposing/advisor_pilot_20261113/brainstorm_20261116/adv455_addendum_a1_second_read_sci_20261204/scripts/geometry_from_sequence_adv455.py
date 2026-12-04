#!/usr/bin/env python3
"""ADV-455 part 3a (own script): the A1 sequence geometry, recomputed from the held NM_016373.4 GenBank record.
usage: python3 -I geometry_from_sequence_adv455.py <input_NM_016373.4.gb>
Only the exon table printed in ADV-416's output (transcript coordinates) is taken as input beside the sequence;
the CDS start is found here from the first ATG that gives a 414-residue ORF, not copied."""
import re
import sys

B = "TCAG"
AA = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODON = {x + y + z: AA[16 * i + 4 * j + k] for i, x in enumerate(B) for j, y in enumerate(B) for k, z in enumerate(B)}
EXONS = {1: (1, 232), 2: (233, 297), 3: (298, 355), 4: (356, 534), 5: (535, 641), 6: (642, 730),
         7: (731, 916), 8: (917, 1181), 9: (1182, 2241)}   # printed in ADV-416 geometry output


def tr(s):
    out = ""
    for i in range(0, len(s) - 2, 3):
        a = CODON[s[i:i + 3]]
        out += a
        if a == "*":
            break
    return out


gb = open(sys.argv[1]).read()
seq = re.sub(r"[^acgt]", "", gb.split("ORIGIN")[1].split("//")[0]).upper()
print("transcript length", len(seq))
# CDS start: first ATG whose ORF is 414 aa + stop
starts = [m.start() for m in re.finditer("ATG", seq) if len(tr(seq[m.start():])) == 415]
print("ATG positions (1-based) giving a 414-aa ORF:", [s + 1 for s in starts][:5])
cs = starts[0]
cds = seq[cs:]
prot = tr(cds)
assert prot.endswith("*")
prot = prot[:-1]
print("protein length", len(prot), "CDS start (1-based transcript)", cs + 1)


def c2t(c):          # c. position -> 0-based index in transcript
    return cs + c - 1


def aa(n):
    return f"{prot[n - 1]}{n}"


print("residues:", " ".join(aa(n) for n in (47, 114, 173, 202, 203, 230, 232, 260, 264, 265, 293, 297, 352, 353, 372)))
for e, (a, b) in EXONS.items():
    print(f"exon {e}: len {b - a + 1} mod3 {(b - a + 1) % 3}  c.{a - cs}..c.{b - cs}")
print("exons 5-8 total nt:", sum(EXONS[e][1] - EXONS[e][0] + 1 for e in (5, 6, 7, 8)),
      " mod3:", sum(EXONS[e][1] - EXONS[e][0] + 1 for e in (5, 6, 7, 8)) % 3)


def delete_c(c1, c2):
    i, j = c2t(c1), c2t(c2)
    return seq[:i] + seq[j + 1:]


for name, (c1, c2) in {"exons 6-8 (c.517_1056)": (517, 1056), "exon 7 (c.606_791)": (606, 791)}.items():
    mut = delete_c(c1, c2)
    p = tr(mut[cs:])
    stop = p.endswith("*")
    p = p.rstrip("*")
    print(f"\n{name}: deleted nt {c2 - c1 + 1}; product {len(p)} aa; ends with stop: {stop}")
    # junction
    first = (c1 - 1) // 3 + 1              # codon containing c1
    last = (c2 - 1) // 3 + 1
    print(f"  first deleted base in codon {first} (position in codon {(c1 - 1) % 3 + 1}); last deleted base in codon {last} (position {(c2 - 1) % 3 + 1})")
    jc = first                              # product residue index at junction
    print("  product residues around the junction:", p[jc - 3:jc + 3], "(product positions", jc - 2, "to", jc + 3, ")")
    print("  wild-type residues around the cut:   ", prot[first - 3:first + 1], "...", prot[last - 1:last + 3])
    print(f"  junction product residue {p[jc - 1]}{jc}; wild-type residue at codon {first} is {prot[first - 1]}, at codon {last} is {prot[last - 1]}")
    # does the product equal the 'conventional' p.X-Y del (codon-aligned deletion)?
    conv = prot[:first] + prot[last:] if (c1 - 1) % 3 else prot[:first - 1] + prot[last:]
    print("  product equals conventional codon-aligned deletion of residues %d_%d: %s" % ((first + 1 if (c1 - 1) % 3 else first), last, p == (prot[:first] + prot[last:])))
    if (c1 - 1) % 3 == 0:
        print("  codon-aligned; product == wild type minus residues", first, "to", last, ":", p == prot[:first - 1] + prot[last:])
    # kDa at 110 Da / residue
    print("  size difference at 110 Da per residue: %.1f kDa" % ((len(prot) - len(p)) * 0.110))
    # renumbering of Y293 and K297
    print("  Y293, K297 in product:", [i + 1 for i, ch in enumerate(p) if p[i:i + 1] == "Y"][:0] or "see below")

# renumbering by position for exon 7 product
mut = delete_c(606, 791)
p7 = tr(mut[cs:]).rstrip("*")
print("\nexon-7 product residue at 231 / 235:", p7[230], p7[234], " (wild type 293 / 297:", prot[292], prot[296], ")")
# whether c.606 == c.792 base (would make c.606_791del equal to c.607_792del)
print("bases: c.606 =", seq[c2t(606)], " c.792 =", seq[c2t(792)], " c.791 =", seq[c2t(791)], " c.605 =", seq[c2t(605)])
mut_b = delete_c(607, 792)
print("c.607_792del gives same cDNA as c.606_791del:", mut_b == delete_c(606, 791))
# WW domain span and the first 172 / last 62 residues kept
print("exon 6-8 product = residues 1-172 + 353-414:", tr(delete_c(517, 1056)[cs:]).rstrip("*") == prot[:172] + prot[352:])

# ---- part 5: the Delta5-8 product of PMID 16288044 (contiguous skip of exons 5 to 8, c.410_1056) and Tyr287 / Tyr33
d58 = delete_c(410, 1056)
p58 = tr(d58[cs:])
print("\nexons 5-8 skipped (c.410_1056, 647 nt, mod3 = %d): product %d residues (stop included: %s)" % (647 % 3, len(p58.rstrip('*')), p58.endswith('*')))
print("  shared N-terminal residues with wild type:", next(i for i in range(len(p58)) if i >= len(prot) or p58[i] != prot[i]))
print("  product tail after the junction:", p58[130:])
print("  Y33:", aa(33), " Y287:", aa(287), "(in exon 8 c.792..c.1056: codon 287 = c.%d..c.%d)" % (286 * 3 + 1, 287 * 3))
print("  Y287 deleted by exons 6-8 product (173..352)? ", 173 <= 287 <= 352, "; by exon 7 product (203..264)? ", 203 <= 287 <= 264)
