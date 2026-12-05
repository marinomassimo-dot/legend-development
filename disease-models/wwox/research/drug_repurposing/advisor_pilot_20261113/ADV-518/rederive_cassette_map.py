#!/usr/bin/env python3
"""ADV-518: re-derive the Grik1 insert/skip/other classes from the Ensembl r92 mouse cDNA with the motif rule
that kainate_transfer.py states (LEFT+CASSETTE+RIGHT = insert; LEFT+RIGHT = skip; found in any of three frames),
written here independently (own translation), and compare with results/cassette_map.tsv.
Usage: rederive_cassette_map.py <cdna.fa.gz> <cassette_map.tsv>. The motif strings are carried from that script;
the curated rat reference (UniProt P22756) behind them is NOT re-fetched here."""
import csv, gzip, sys

LEFT, CASSETTE, RIGHT = "KSRKNNDIEQ", "KGKSSRLRFYFRNKVRFHGSKTESLGVEK", "CLSFNAIMEELG"
print("cassette length", len(CASSETTE))
bases = "TCAG"
aa = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
code = {a + b + c: aa[16 * i + 4 * j + k] for i, a in enumerate(bases) for j, b in enumerate(bases) for k, c in enumerate(bases)}


def translate(seq, f):
    return "".join(code.get(seq[i:i + 3], "X") for i in range(f, len(seq) - 2, 3))


recs = {}
name = None
for line in gzip.open(sys.argv[1], "rt"):
    if line.startswith(">"):
        name = line[1:].split()[0] if "gene_symbol:Grik1 " in line else None
        if name:
            recs[name] = []
    elif name:
        recs[name].append(line.strip())
mine = {}
for t, parts in recs.items():
    seq = "".join(parts)
    prots = [translate(seq, f) for f in range(3)]
    ins = any(LEFT + CASSETTE + RIGHT in p for p in prots)
    skp = any(LEFT + RIGHT in p for p in prots)
    mine[t] = "insert" if ins else "skip" if skp else "other"
held = {r["transcript"]: r["cassette"] for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")}
print("Grik1 transcripts in r92:", len(mine), "held map:", len(held))
print("identical to held map:", mine == held)
for t in sorted(mine):
    print(t, mine[t], held.get(t))
