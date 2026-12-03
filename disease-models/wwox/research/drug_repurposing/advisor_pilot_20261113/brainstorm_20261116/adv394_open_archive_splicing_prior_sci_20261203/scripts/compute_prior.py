#!/usr/bin/env python3
"""ADV-394: first-exonic-base comparison sets from the open Vex-seq processed tables.

Usage: python3 -I compute_prior.py <dir with the deposit tables> <out dir>

Inputs (names as in the public Vex-seq code deposit, MIT licence, GEO GSE113163 for the raw PSI):
  processed_files_delta_PSI_values.tsv
  preprocess_data_68_97_final_sequences_fixed.tsv
Rule fixed in PREDICTIONS_ADV394_FIXED_BEFORE_ANY_TABLE.md (not altered after values):
  S1 = any substitution at the first exonic base of the (cassette) exon of its reporter.
  S2 = S1 restricted to G>A (transcript orientation) at +1, +2 = G, -3 pyrimidine, -1 = G.
  aberrant = |delta_PSI| >= 10 percentage points (primary); >= 20 (sensitivity).
Coordinate convention verified on the sequences (AG before / GT after, 113 exon windows):
  '+' strand: first exonic base at genomic position == 'Exon up'; last == 'Exon down';
  '-' strand: Sequence is in transcript orientation; first exonic base at genomic == 'Exon down';
  last == 'Exon up'; offset in Sequence of genomic position p is (Down Int Adj - p).
"""
import csv, sys, math, os, collections

D, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
comp = str.maketrans("ACGT", "TGCA")


def rc(s):
    return s.translate(comp)[::-1]


def cp_interval(k, n, alpha=0.05):
    """Exact Clopper-Pearson interval by bisection on the binomial tail (no scipy)."""
    def cdf(x, n_, p):  # P(X <= x)
        return sum(math.comb(n_, i) * p ** i * (1 - p) ** (n_ - i) for i in range(0, x + 1))
    if n == 0:
        return (float("nan"), float("nan"))
    lo = 0.0
    if k > 0:
        a, b = 0.0, 1.0
        for _ in range(100):
            m = (a + b) / 2
            # P(X >= k | p=m) = 1 - cdf(k-1)
            if 1 - cdf(k - 1, n, m) < alpha / 2:
                a = m
            else:
                b = m
        lo = (a + b) / 2
    hi = 1.0
    if k < n:
        a, b = 0.0, 1.0
        for _ in range(100):
            m = (a + b) / 2
            if cdf(k, n, m) > alpha / 2:
                a = m
            else:
                b = m
        hi = (a + b) / 2
    return (lo, hi)


seqrows = {}
for r in csv.DictReader(open(os.path.join(D, "preprocess_data_68_97_final_sequences_fixed.tsv")), delimiter="\t"):
    if r["reference"] == "Control":
        continue
    vid = "_".join([r["chromosome"], r["position"], r["reference"], r["alternative"]])
    seqrows.setdefault(vid, r)

dpsi = {}
for r in csv.DictReader(open(os.path.join(D, "processed_files_delta_PSI_values.tsv")), delimiter="\t"):
    dpsi[r["variant"]] = r

log = collections.Counter()
table = []
for vid, d in dpsi.items():
    r = seqrows.get(vid)
    if r is None:
        log["delta_table_variant_without_sequence_row"] += 1
        continue
    pos = int(r["position"]); di = int(r["Down Int Adj"]); ui = int(r["Upstream Int Adj"])
    eu = int(r["Exon up"]); ed = int(r["Exon down"]); strand = r["strand"]; t = r["Sequence"]
    ref, alt = r["reference"], r["alternative"]
    if len(ref) != 1 or len(alt) != 1:
        log["not_a_single_nucleotide_substitution"] += 1
        continue
    if strand == "+":
        off = pos - ui
        first_pos, last_pos = eu, ed
        tref, talt = ref, alt
        st = first_pos - ui
    else:
        off = di - pos
        first_pos, last_pos = ed, eu
        tref, talt = ref.translate(comp), alt.translate(comp)
        st = di - first_pos
    if not (0 <= off < len(t)) or t[off] != talt:
        log["variant_base_not_found_in_sequence"] += 1
        continue
    # exon-relative index (1 = first exonic base)
    if strand == "+":
        rel = pos - first_pos + 1
        exon_len = ed - eu + 1
    else:
        rel = first_pos - pos + 1
        exon_len = ed - eu + 1
    if rel < 1 or rel > exon_len:
        pos_class = "intron_or_flank"
    elif rel == 1:
        pos_class = "first_exonic_base"
    elif rel == exon_len:
        pos_class = "last_exonic_base"
    else:
        pos_class = "exon_internal"
    ag_ok = t[st - 2:st] == "AG"
    ctx_m3 = t[st - 3] if st >= 3 else "?"
    ctx_m1 = t[st - 1]
    plus2 = t[st + 1]
    dm = float(d["delta_PSI"]); dk = float(d["delta_psi_K"]); dh = float(d["delta_psi_H"])
    table.append(dict(variant=vid, strand=strand, exon_first_genomic=first_pos, pos_class=pos_class,
                      transcript_ref=tref, transcript_alt=talt, acceptor_AG_before_exon=ag_ok,
                      m3=ctx_m3, m1=ctx_m1, plus2=plus2, mean_PSI_ref_free=d["mean_PSI"],
                      delta_psi_K=dk, delta_psi_H=dh, delta_PSI=dm))

print("log:", dict(log))
print("variants with a sequence row and a single substitution:", len(table))
cls = collections.Counter(x["pos_class"] for x in table)
print("position classes:", dict(cls))

s1 = [x for x in table if x["pos_class"] == "first_exonic_base" and x["acceptor_AG_before_exon"]]
s1_noag = [x for x in table if x["pos_class"] == "first_exonic_base" and not x["acceptor_AG_before_exon"]]
print("S1 first-base variants with AG before the exon:", len(s1), "; without AG (excluded, listed):", len(s1_noag))


def s2_rule(x):
    return (x["transcript_ref"] == "G" and x["transcript_alt"] == "A" and x["plus2"] == "G"
            and x["m3"] in "CT" and x["m1"] == "G")


s2 = [x for x in s1 if s2_rule(x)]
# one step wider, reported as context only (not the rule): G>A at +1 regardless of +2 / -3
s1_ga = [x for x in s1 if x["transcript_ref"] == "G" and x["transcript_alt"] == "A"]
print("S2:", len(s2), "; G>A at +1 any context:", len(s1_ga))


def report(name, xs):
    out = []
    for cut in (10.0, 20.0):
        n = len(xs)
        k = sum(1 for x in xs if abs(x["delta_PSI"]) >= cut)
        lo, hi = cp_interval(k, n)
        out.append((name, cut, n, k, (k / n) if n else float("nan"), lo, hi))
    return out


rows_out = []
for name, xs in (("S1_first_exonic_base_AG_acceptor", s1), ("S1_first_base_G>A_any_context", s1_ga),
                 ("S2_rule", s2), ("last_exonic_base_all_comparison_only", [x for x in table if x["pos_class"] == "last_exonic_base"]),
                 ("exon_internal_all_comparison_only", [x for x in table if x["pos_class"] == "exon_internal"])):
    rows_out += report(name, xs)
print("set\tcut(pp)\tn\tk\tk/n\tCP_lo\tCP_hi")
for r in rows_out:
    print("%s\t%.0f\t%d\t%d\t%.3f\t%.3f\t%.3f" % r)

# per-cell-line concordance of the call in S1 (K562 and HepG2 alone at the 10-point cut)
for lab, key in (("K562", "delta_psi_K"), ("HepG2", "delta_psi_H")):
    n = len(s1); k = sum(1 for x in s1 if abs(x[key]) >= 10)
    lo, hi = cp_interval(k, n)
    print("S1 %s alone at 10 pp: %d/%d = %.3f (%.3f to %.3f)" % (lab, k, n, k / n if n else float('nan'), lo, hi))

fields = ["variant", "strand", "exon_first_genomic", "pos_class", "transcript_ref", "transcript_alt",
          "acceptor_AG_before_exon", "m3", "m1", "plus2", "delta_psi_K", "delta_psi_H", "delta_PSI"]
with open(os.path.join(OUT, "S1_first_exonic_base_rows.tsv"), "w") as fh:
    w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    for x in s1 + s1_noag:
        w.writerow(x)
with open(os.path.join(OUT, "set_summary.tsv"), "w") as fh:
    fh.write("set\tcut_pp\tn\tk\tfraction\tCP_lo\tCP_hi\n")
    for r in rows_out:
        fh.write("%s\t%.0f\t%d\t%d\t%.4f\t%.4f\t%.4f\n" % r)
