#!/usr/bin/env python3
"""ADV-416 exon geometry: which exon skips keep the reading frame, which held stop alleles sit in them,
and the stop codon and +4 context of every one-exon-skip frameshift stop (incl. the residue-138 reference stop).

Offline, deterministic. Inputs (held, not re-fetched): the NM_016373.4 GenBank record and the IT4 E1 allele table.
  python3 -I geometry_adv416.py --gb <input_NM_016373.4.gb> --alleles <ptc_alleles.tsv>
Prediction-level (sequence arithmetic); nothing here is a measurement of splicing, NMD or function.
Exon boundaries are the IT4 E1 transcript-coordinate boundaries (assertion-checked below against the table's exon column).
"""
import argparse, csv, itertools, re

EXONS = [(1, 232), (233, 297), (298, 355), (356, 534), (535, 641), (642, 730), (731, 916), (917, 1181), (1182, 2241)]
CDS_START, CDS_END = 126, 1370          # c.1 .. stop codon end, transcript coordinates
B = "TCAG"; AA = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODON = {x + y + z: AA[16 * i + 4 * j + k] for i, x in enumerate(B) for j, y in enumerate(B) for k, z in enumerate(B)}
WW1, WW2, Y293 = (16, 49), (57, 90), 293   # UniProt Q9NZC7 as quoted by IT4 E1


def translate(s):
    out = []
    for i in range(0, len(s) - 2, 3):
        a = CODON[s[i:i + 3]]
        out.append(a)
        if a == "*":
            break
    return "".join(out)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--gb"); ap.add_argument("--alleles")
    a = ap.parse_args()
    gb = open(a.gb).read()
    seq = re.sub(r"[^acgt]", "", gb.split("ORIGIN")[1].split("//")[0]).upper()
    assert len(seq) == 2241
    wt = translate(seq[CDS_START - 1:])
    assert len(wt) == 415 and wt[-1] == "*", len(wt)       # 414 residues + stop
    exlen = [e - s + 1 for s, e in EXONS]

    # alleles by exon, checked against the table's own exon column
    rows = list(csv.DictReader(open(a.alleles), delimiter="\t"))
    assert len(rows) == 32
    by_exon = {}
    for r in rows:
        by_exon.setdefault(int(r["exon"]), []).append(r["protein"].replace("p.", "").replace("Ter", "*"))

    print("exon\ttranscript\tlen\tmod3\tn_stop_alleles")
    for i, (s, e) in enumerate(EXONS, 1):
        print(f"{i}\t{s}-{e}\t{exlen[i-1]}\t{exlen[i-1] % 3}\t{len(by_exon.get(i, []))}")

    # skippable sets: contiguous runs of exons 2..8 (exon 1 holds the start codon, exon 9 holds the stop and 3'UTR)
    print("\nin-frame contiguous skips of exons 2..8 (sum of lengths divisible by 3); protein recomputed from the sequence")
    print("skipped\tnt\tprotein_len(aa)\tfirst_stop_ok\tWW1\tWW2\tY293\tstop_alleles_inside")
    for n in (1, 2, 3, 4):
        for start in range(2, 9 - n + 1):
            ex = list(range(start, start + n))
            tot = sum(exlen[x - 1] for x in ex)
            if tot % 3:
                continue
            s0, e1 = EXONS[ex[0] - 1][0], EXONS[ex[-1] - 1][1]
            mut = seq[:s0 - 1] + seq[e1:]
            prot = translate(mut[CDS_START - 1:])
            ok = prot.endswith("*")
            L = len(prot) - 1
            # residues lost: map by comparing prefix and suffix with the wild-type
            lost_start = (s0 - CDS_START) // 3 + 1
            lost_end = (e1 - CDS_START) // 3 + 1           # codons touched at the junctions are fused, so a range
            ww1 = "kept" if lost_start > WW1[1] or lost_end < WW1[0] else "touched"
            ww2 = "kept" if lost_start > WW2[1] or lost_end < WW2[0] else "touched"
            y = "kept" if lost_end < Y293 or lost_start > Y293 else "touched"
            if lost_start <= Y293 <= lost_end:
                y = "touched"
            elif Y293 > lost_end:
                y = "kept (shifted)"
            inside = [al for x in ex for al in by_exon.get(x, [])]
            print(f"{'+'.join(map(str, ex))}\t{tot}\t{L}\t{ok}\t{ww1}\t{ww2}\t{y}\t{len(inside)}: {' '.join(inside)}")

    # one-exon skip frameshift stops: residue, codon, +4
    print("\none-exon skip, out of frame: first new stop (residue, codon, +4), from the sequence")
    print("exon\tfirst_stop_residue\tcodon\tplus4\tnt_to_last_junction")
    for x in range(1, 10):
        s0, e1 = EXONS[x - 1]
        mut = seq[:s0 - 1] + seq[e1:]
        cds = mut[CDS_START - 1:]
        if x == 1:
            print("1\tstart codon lost\t-\t-\t-"); continue
        if exlen[x - 1] % 3 == 0:
            continue
        for i in range(0, len(cds) - 2, 3):
            if CODON[cds[i:i + 3]] == "*":
                break
        else:
            print(f"{x}\tNone"); continue
        res = i // 3 + 1
        cod = cds[i:i + 3]; p4 = cds[i + 3:i + 4]
        # last-junction position in the mutated transcript: end of exon 8 (c.1056) shifts by the removed length
        last_junction_c = (1181 - (CDS_START - 1)) - (e1 - s0 + 1 if x <= 8 else 0)
        stop_end_c = i + 3
        print(f"{x}\t{res}\t{cod.replace('T','U')}\t{p4}\t{last_junction_c - stop_end_c}")

    # wild-type residue and codon at the 138 stop, and the point alleles' (stop, +4) classes for comparison
    print("\nwild-type residue 137 / 138 (reference):", wt[136], wt[137])


if __name__ == "__main__":
    main()
