#!/usr/bin/env python3
"""ADV-518: recompute from the raw GEO TPM tables (transcript level) (a) the Grik5/Grik1 ratio of group means
and (b) the Grik1 insert fraction, independent of the held derived tables.
Usage: recompute_from_raw_tpm.py <cdna.fa.gz> <cassette_map.tsv> <GSE158681 table.gz> <GSE158682 table.gz>
Gene symbols come from the Ensembl r92 cDNA header; cassette classes from cassette_map.tsv (read, not re-derived)."""
import csv, gzip, re, sys
from collections import defaultdict

fa, cmap, t81, t82 = sys.argv[1:5]
tx2gene = {}
for line in gzip.open(fa, "rt"):
    if line.startswith(">"):
        m = re.match(r">(\S+).*?gene_symbol:(\S+)", line)
        if m:
            tx2gene[m.group(1)] = m.group(2)
cass = {r["transcript"]: r["cassette"] for r in csv.DictReader(open(cmap), delimiter="\t")}
GENES = ["Grik5", "Grik4", "Grik3", "Grik2", "Grik1"]


def load(path):
    rd = csv.reader(gzip.open(path, "rt"), delimiter="\t")
    hdr = next(rd)
    samples = hdr[3:]
    gene = defaultdict(lambda: defaultdict(float))
    ins = defaultdict(float)
    skp = defaultdict(float)
    oth = defaultdict(float)
    missing = set()
    for row in rd:
        tx = row[0]
        g = tx2gene.get(tx)
        if g is None:
            g = tx2gene.get(tx.split(".")[0])
        for s, v in zip(samples, row[3:]):
            if g in GENES:
                gene[g][s] += float(v)
            if tx in cass:
                c = cass[tx]
                (ins if c == "insert" else skp if c == "skip" else oth)[s] += float(v)
    return samples, gene, ins, skp, oth


GROUPS = {
    "GSE158681": {
        "Syn_ctrl": ["S_Ctrl_1", "S_Ctrl_2"], "Syn_cKO": ["S_KO_1", "S_KO_2", "S_KO_3"],
        "Nestin_ctrl": ["N_Ctrl_1", "N_Ctrl_2"], "Nestin_cKO": ["N_KO_1", "N_KO_2"],
        "germline_WT": ["WT_1", "WT_2", "WT_3"], "germline_KO": ["KO_1", "KO_2"]},
    "GSE158682": {
        "Syn_ctrl": ["CRTX_S_Ctrl_%d" % i for i in (1, 2, 3, 4)], "Syn_cKO": ["CRTX_S_KO_%d" % i for i in (1, 2, 3)]},
}
for acc, path in (("GSE158681", t81), ("GSE158682", t82)):
    samples, gene, ins, skp, oth = load(path)
    print("##", acc, "samples", len(samples), "Grik1 transcripts in cassette map with nonzero total:",
          sum(1 for s in samples if ins[s] + skp[s] + oth[s] > 0))
    for grp, ss in GROUPS[acc].items():
        mean = {g: sum(gene[g][s] for s in ss) / len(ss) for g in GENES}
        print("%-12s n=%d  " % (grp, len(ss)) + " ".join("%s=%.2f" % (g, mean[g]) for g in GENES) +
              "  Grik5/Grik1=%.2f" % (mean["Grik5"] / mean["Grik1"]))
    if acc == "GSE158681":
        for grp, ss in GROUPS[acc].items():
            fr = [ins[s] / (ins[s] + skp[s]) for s in ss]
            print("   insert fraction (mean of libraries) %-12s %.4f   libraries %s" % (grp, sum(fr) / len(fr), ["%.3f" % x for x in fr]))
