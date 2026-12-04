#!/usr/bin/env python3
"""ADV-415: aggregate genotype-class counts from published per-patient tables.

Reads, from the held files only (paths below), Oliver 2023 Tables 1-2 (PMC XML) and
Piard 2019 Supplementary Table 1 (held text conversion), and prints ONLY class-level
counts (class, numerator, assessed, not reported). It never prints a per-patient row.
The Al-Baradie 2022 counts are entered by hand below as class-level tuples (the paper's
Tables 1-2 are text in the held PDF; 9 patients); the blind recompute checks them.

Run:  python3 -I count_class_aggregates.py
No third-party package is needed (exact intervals and Fisher's exact test use math only).
"""
import math
import re
import xml.etree.ElementTree as ET
from collections import OrderedDict, defaultdict

FILES = "/home/desktop/legend-development/files/fulltext/"
OLI_XML = FILES + "PMID36779245_Oliver2023_PMC_r2.xml"
PIA_TXT = FILES + "d5b_it_20261116/PMID30356099_supp1.txt"

# ---------------------------------------------------------------- statistics (math only)

def binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))


def clopper_pearson(k, n, alpha=0.05):
    """Exact two-sided interval for k of n."""
    def bisect(f, lo, hi):
        for _ in range(80):
            mid = (lo + hi) / 2
            if f(mid) > 0:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    lo = 0.0 if k == 0 else bisect(lambda p: -(1 - binom_cdf(k - 1, n, p) - alpha / 2), 0.0, 1.0)
    hi = 1.0 if k == n else bisect(lambda p: binom_cdf(k, n, p) - alpha / 2, 0.0, 1.0)
    return lo, hi


def fisher_two_sided(a, n1, b, n2):
    """Two-sided Fisher exact (sum of tables with probability <= observed) for a/n1 vs b/n2."""
    total = a + b
    N = n1 + n2

    def pmf(x):
        return math.comb(n1, x) * math.comb(n2, total - x) / math.comb(N, total)
    p_obs = pmf(a)
    lo, hi = max(0, total - n2), min(n1, total)
    return min(1.0, sum(pmf(x) for x in range(lo, hi + 1) if pmf(x) <= p_obs * (1 + 1e-9)))


# ---------------------------------------------------------------- Oliver 2023

def load_oliver():
    t = ET.parse(OLI_XML)
    tabs = {}
    for tw in t.getroot().iter("table-wrap"):
        lab = tw.findtext("label")
        if lab in ("TABLE 1", "TABLE 2"):
            rows = OrderedDict()
            for r in tw.find(".//table").findall(".//tr"):
                cells = ["".join(c.itertext()).strip().replace("\n", " ") for c in r]
                rows[cells[0]] = cells[1:]
            tabs[lab] = rows
    comb = tabs["TABLE 1"]["Genetic combination"]
    assert len(comb) == 12  # 13 patients; one cell has colspan 2 (patients 9 and 10 share it)
    pat_entries = list(range(0, 8)) + [8, 8] + [9, 10, 11]
    cmap = {"Missense/missense": "M", "Null/null": "N", "Missense/null": "X"}
    cls = [cmap[comb[e]] for e in pat_entries]
    return tabs, cls


def row(tab, start):
    for k, v in tab.items():
        if k.startswith(start):
            return v
    raise KeyError(start)


def oliver_outcomes(tabs):
    T1, T2 = tabs["TABLE 1"], tabs["TABLE 2"]
    yes = lambda v: v.strip().lower().startswith("yes")
    isna = lambda v: v.strip().upper() in ("NA", "")
    mri = row(T2, "MRI findings")
    assert len(mri) == 13

    def mri_has(*pats):
        return [("1" if any(re.search(p, m) for p in pats) else "0") for m in mri]

    out = OrderedDict()
    # key: (domain, outcome) -> (values, positive_fn, na_fn)
    out[("D2", "drug-resistant")] = (row(T2, "Drug"), yes, isna)
    out[("D3", "profound intellectual disability")] = (row(T1, "Intellectual"), lambda v: v.strip().lower() == "profound", isna)
    out[("D4", "not ambulant")] = (row(T1, "Walking"), lambda v: v.strip().lower() == "no", isna)
    out[("D4", "axial hypotonia")] = (row(T1, "Axial hypotonia"), yes, isna)
    out[("D4", "spasticity or limb hypertonia")] = (row(T1, "Spasticity"), yes, isna)
    out[("D4", "movement disorder named")] = (row(T1, "Movement disorder"), lambda v: v.strip().lower() != "no", isna)
    out[("D4", "scoliosis")] = (row(T1, "Scoliosis"), yes, isna)
    out[("D5", "no speech (nonverbal)")] = (row(T1, "Speech"), lambda v: v.strip().lower() == "nonverbal", isna)
    out[("D6", "poor or absent eye contact")] = (row(T1, "Ophthalmologic"), lambda v: "eye contact" in v.lower(), isna)
    out[("D6", "optic atrophy on MRI text")] = (mri_has(r"\bOA\b"), lambda v: v == "1", isna)
    out[("D8", "acquired microcephaly")] = (row(T1, "Acquired micro"), yes, isna)
    out[("D8", "feeding tube")] = (row(T1, "Feeding tube"), yes, isna)
    out[("D8", "short stature (>= 3 SD below)")] = (row(T1, "Short stature"), yes, isna)
    out[("D9", "thin CC named")] = (mri_has(r"thin CC"), lambda v: v == "1", isna)
    out[("D9", "atrophy named")] = (mri_has(r"atrophy"), lambda v: v == "1", isna)
    out[("D9", "abnormal WM T2 or WM signal named")] = (
        mri_has(r"inc T2 (?!dorsal)", r"abn T2 (Fr|WM|PVWM)", r"abn WM signal", r"T2 change PVWM"),
        lambda v: v == "1", isna)
    out[("D9", "small or atrophic hippocampus named")] = (mri_has(r"HiC"), lambda v: v == "1", isna)
    out[("D9", "delayed, poor or abnormal myelination named")] = (mri_has(r"myelination"), lambda v: v == "1", isna)
    out[("D9", "restricted diffusion named")] = (mri_has(r"res diff"), lambda v: v == "1", isna)
    out[("D9", "cerebellar or vermis named")] = (mri_has(r"vermis", r"cerebellum"), lambda v: v == "1", isna)
    out[("D10", "deceased at report")] = (row(T1, "Age, sex"), lambda v: "dec" in v.lower(), isna)
    return out


# ---------------------------------------------------------------- Piard 2019, Supplementary Table 1

def load_piard():
    rows = defaultdict(dict)
    for line in open(PIA_TXT, encoding="utf-8"):
        m = re.match(r"Patient (\d+) \| ([^:]+): (.*)$", line.rstrip("\n"))
        if m:
            rows[m.group(2).strip()][int(m.group(1))] = m.group(3).strip()
    return rows


def allele_type(s):
    s = s.lower()
    if "missense" in s:
        return "M"
    if "out of frame" in s or "out-of-frame" in s:
        return "T"
    if "in frame" in s or "in-frame" in s:
        return "I"
    return "T"  # splice site, frameshift, stop gained, whole-exon 1-4 deletion


def piard_class(mut):
    """Class rule (fixed before counting): M both missense; N both truncating (nonsense, frameshift,
    canonical splice, out-of-frame deletion, deletion of exons 1-4); X one missense + one truncating;
    I = at least one in-frame deletion or duplication (kept apart); None = no genotype printed."""
    if mut is None or mut.upper() == "NA":
        return "None"
    s = mut.strip()
    if s.lower().startswith("homozygous"):
        a = [allele_type(s), allele_type(s)]
    else:
        parts = [p.strip() for p in s.split(" / ")]
        a = [allele_type(p) for p in parts]
        if len(a) == 1:
            a = a * 2
    if "I" in a:
        return "I"
    if a == ["M", "M"]:
        return "M"
    if all(x == "T" for x in a):
        return "N"
    return "X"


def piard_outcomes(rows):
    na = lambda v: v.strip().upper() in ("NA", "")
    notyes = lambda v: v.strip().lower().startswith("no") and not v.strip().lower().startswith("no able")
    out = OrderedDict()
    out[("D2", "drug-resistant")] = ("Drug resistance", lambda v: v.strip().lower() == "yes", na)
    out[("D3", "profound (vs severe or unspecified)")] = ("Developmental delay", lambda v: v.strip().lower() == "profound", na)
    out[("D4", "not walking")] = ("Age of walking", lambda v: "able to walk" in v.lower(), na)
    out[("D4", "not sitting")] = ("Age of sitting", lambda v: "able to sit" in v.lower(), na)
    out[("D4", "hypotonia (any)")] = ("Hypotonia", lambda v: not v.strip().lower().startswith("no"), na)
    out[("D4", "spasticity or hypertonia")] = ("Spasticity/ hypertonia", lambda v: not v.strip().lower().startswith("no"), na)
    out[("D4", "movement disorder named")] = ("Movement disorder", lambda v: not v.strip().lower().startswith("no"), na)
    out[("D4", "scoliosis or kyphosis")] = ("Scoliosis/kyphosis", lambda v: not v.strip().lower().startswith("no"), na)
    out[("D5", "no speech")] = ("Age of first words/Language abilities", lambda v: "able to speak" in v.lower(), na)
    # the stored value starts with the field label "present/absent:" which must be stripped first
    out[("D6", "absent or poor eye contact")] = ("Eye contact", lambda v: bool(re.search(r"absent|poor", v.lower().split(":", 1)[-1])), na)
    out[("D6", "fundus abnormal")] = ("Fundus oculi", lambda v: v.strip().lower() != "normal", na)
    out[("D6", "ERG or VEP abnormal")] = ("Electrodiagnostic test results (ERG/VEPs)",
                                         lambda v: any(w in v.lower() for w in ("altered", "alternated", "abnormal", "dystrophy")), na)
    out[("D8", "feeding tube")] = ("Need for feeding tube", lambda v: v.strip().lower().startswith("yes"), na)
    out[("D8", "OFC <= -3 SD at last exam")] = ("OFC at last examination (SD)", lambda v: float(v.replace(",", ".")) <= -3, na)
    out[("D8", "height <= -3 SD at last exam")] = ("Height at last examination (SD)", lambda v: float(v.replace(",", ".")) <= -3, na)
    mri = lambda *pats: (lambda v: any(re.search(p, v.lower()) for p in pats))
    out[("D9", "MRI abnormal named")] = ("Main anomalies", lambda v: not re.match(r"^normal", v.strip().lower()), na)
    out[("D9", "thin, hypoplastic or atrophic CC named")] = ("Main anomalies", mri(r"thin cc|thin and atrophic cc|atrophic cc|cc hypoplasia|cc atrophy"), na)
    out[("D9", "atrophy named")] = ("Main anomalies", mri(r"atroph"), na)
    out[("D9", "WM hypersignal named")] = ("Main anomalies", mri(r"white matter hypersignal", r"hypersignal of the periventricular white matter"), na)
    out[("D9", "delayed myelination named")] = ("Main anomalies", mri(r"delay in myelination|delayed myelination"), na)
    # NA means "not printed", not "alive": the whole class is the denominator and the count is a lower bound
    out[("D10", "age of death printed (lower bound; NA is not 'alive')")] = ("Age of death", lambda v: v.strip().upper() not in ("NA", ""), lambda v: False)
    return out


# ---------------------------------------------------------------- Al-Baradie 2022 (hand entered, class level)
# (numerator, assessed, not reported) per class; own cohort, 9 patients from 6 families, all homozygous
# class rule: the authors' Table 2 zygosity and type of mutation (missense = M, nonsense or splice site = N)
ALB_DENOM = {"M": 4, "N": 5, "X": 0}
ALB = OrderedDict([
    (("D4", "not ambulant"), {"M": (3, 4, 0), "N": (5, 5, 0), "X": (0, 0, 0)}),
    (("D4", "hypertonia (tone row)"), {"M": (3, 4, 0), "N": (5, 5, 0), "X": (0, 0, 0)}),
    (("D6", "optic atrophy yes (clinical row)"), {"M": (1, 4, 0), "N": (3, 5, 0), "X": (0, 0, 0)}),
    (("D8", "microcephaly yes"), {"M": (1, 4, 0), "N": (5, 5, 0), "X": (0, 0, 0)}),
    (("D9", "CC thinning or absence named"), {"M": (0, 4, 0), "N": (4, 4, 1), "X": (0, 0, 0)}),
    (("D9", "atrophy or volume loss named"), {"M": (3, 4, 0), "N": (1, 4, 1), "X": (0, 0, 0)}),
])


# ---------------------------------------------------------------- tally

def tally(values, classes, pos, na, class_list):
    res = OrderedDict()
    for c in class_list:
        idx = [i for i in range(len(values)) if classes[i] == c]
        nr = sum(1 for i in idx if na(values[i]))
        num = sum(1 for i in idx if (not na(values[i])) and pos(values[i]))
        res[c] = (num, len(idx) - nr, nr)
    return res


def fmt(t):
    return f"{t[0]}/{t[1]}" + (f" (nr {t[2]})" if t[2] else "")


def main():
    tabs, ocls = load_oliver()
    oo = oliver_outcomes(tabs)
    prows = load_piard()
    mut = prows["Mutation type"]
    pcls = [piard_class(mut.get(p)) for p in range(1, 21)]
    from collections import Counter
    print("OLI class denominators (patients):", dict(Counter(ocls)))
    print("PIA S1 class denominators (patients; M, N, X strict; I = in-frame-containing; None = no genotype):", dict(Counter(pcls)))
    print()
    O, P = {}, {}
    print("## OLI (Tables 1-2)")
    for k, (vals, pos, na) in oo.items():
        O[k] = tally(vals, ocls, pos, na, "MNX")
        print(k, " | ".join(f"{c} {fmt(v)}" for c, v in O[k].items()))
    print("\n## PIA S1")
    for k, (rowname, pos, na) in piard_outcomes(prows).items():
        vals = [prows[rowname].get(p, "NA") for p in range(1, 21)]
        P[k] = tally(vals, pcls, pos, na, ["M", "N", "X", "I", "None"])
        print(k, " | ".join(f"{c} {fmt(v)}" for c, v in P[k].items()))
    # sensitivity: in-frame-containing assigned to N
    print("\n## PIA S1 sensitivity (I added to N):")
    for k in P:
        n = P[k]["N"]; i = P[k]["I"]
        print(k, "N+I", fmt((n[0] + i[0], n[1] + i[1], n[2] + i[2])))
    print("\n## ALB (hand entered)")
    for k, v in ALB.items():
        print(k, " | ".join(f"{c} {fmt(t)}" for c, t in v.items()))

    print("\n## Series-level cells with assessed >= 3: exact 95% interval (Clopper-Pearson), percent")
    for label, src in (("OLI", O), ("PIA", P), ("ALB", ALB)):
        for k, cells in src.items():
            parts = []
            for c, (n, a, r) in cells.items():
                if c in ("M", "N", "X") and a >= 3:
                    lo, hi = clopper_pearson(n, a)
                    parts.append(f"{c} {n}/{a} [{100*lo:.0f}, {100*hi:.0f}]")
            if parts:
                print(label, k, " | ".join(parts))

    # pooled table for outcomes with a comparable definition in 2 or 3 series
    pool_map = [
        (("D2", "drug-resistant"), ("D2", "drug-resistant"), None),
        (("D3", "profound intellectual disability"), ("D3", "profound (vs severe or unspecified)"), None),
        (("D4", "not ambulant"), ("D4", "not walking"), ("D4", "not ambulant")),
        (("D8", "feeding tube"), ("D8", "feeding tube"), None),
        (("D9", "thin CC named"), ("D9", "thin, hypoplastic or atrophic CC named"), ("D9", "CC thinning or absence named")),
        (("D9", "atrophy named"), ("D9", "atrophy named"), ("D9", "atrophy or volume loss named")),
        (("D6", "poor or absent eye contact"), ("D6", "absent or poor eye contact"), None),
        (("D5", "no speech (nonverbal)"), ("D5", "no speech"), None),
        (("D4", "axial hypotonia"), ("D4", "hypotonia (any)"), None),
    ]
    print("\n## POOLED (OLI + PIA strict + ALB where defined; patients; series disjoint per the duplicate check)")
    pooled = {}
    for ok, pk, ak in pool_map:
        row_ = OrderedDict()
        for c in "MNX":
            n = a = r = 0
            for src in (O.get(ok), P.get(pk), ALB.get(ak) if ak else None):
                if src and c in src:
                    n += src[c][0]; a += src[c][1]; r += src[c][2]
            row_[c] = (n, a, r)
        pooled[ok] = row_
        print(ok, " | ".join(f"{c} {fmt(t)}" for c, t in row_.items()))

    print("\n## Exact 95% intervals (Clopper-Pearson) for pooled class proportions with assessed >= 3, and class contrasts")
    for ok, row_ in pooled.items():
        parts = []
        for c, (n, a, r) in row_.items():
            if a >= 3:
                lo, hi = clopper_pearson(n, a)
                parts.append(f"{c} {n}/{a} = {100*n/a:.0f}% [{100*lo:.0f}, {100*hi:.0f}]")
            else:
                parts.append(f"{c} {n}/{a} (n < 3: no interval)")
        s = "; ".join(parts)
        m, nn = row_["M"], row_["N"]
        if m[1] >= 3 and nn[1] >= 3:
            var = not (m[0] == m[1] and nn[0] == nn[1]) and not (m[0] == 0 and nn[0] == 0)
            p = fisher_two_sided(m[0], m[1], nn[0], nn[1])
            s += f" || M vs N Fisher two-sided p = {p:.3f}" + ("" if var else " (no variation: not estimable)")
        print(ok, s)


if __name__ == "__main__":
    main()
