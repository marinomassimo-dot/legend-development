#!/usr/bin/env python3
"""ADV-661: restrict the protein-directed reach of ADV-659 to the held 'stability (rescuable window)' class.
Inputs (all held): ADV-659_setB_families.tsv, ADV-616_families.tsv (this folder);
 ../../../analysis/data/{WWOX_pathogenic_missense_classified.csv, WWOX_residue_rescuability.csv, WWOX_ThermoMPNN_saturation.csv}.
Run:  python3 -I ADV-661_compute.py        (writes nothing)
Every class below is a computed prediction (ThermoMPNN ddG, distance to the catalytic triad), never a measurement."""
import csv, os, re, math, itertools, collections
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, '../../../analysis/data'))
def tsv(p, d='\t'): return list(csv.DictReader(open(p), delimiter=d))
def wilson(k, n, z=1.959964):
    p = k/n; d = 1+z*z/n; c = (p+z*z/(2*n))/d; h = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return max(0, c-h), min(1, c+h)
def fmt(k, n): lo, hi = wilson(k, n); return f"{k}/{n} ({100*lo:.0f}-{100*hi:.0f}%)"
T = {'Ala':'A','Arg':'R','Asn':'N','Asp':'D','Cys':'C','Gln':'Q','Glu':'E','Gly':'G','His':'H','Ile':'I','Leu':'L','Lys':'K','Met':'M','Phe':'F','Pro':'P','Ser':'S','Thr':'T','Trp':'W','Tyr':'Y','Val':'V'}
SAT = {(int(r['position']), r['wildtype'], r['mutation']): float(r['ddG_pred']) for r in tsv(os.path.join(DATA, 'WWOX_ThermoMPNN_saturation.csv'), ',')}
RES = {int(r['resnum']): r for r in tsv(os.path.join(DATA, 'WWOX_residue_rescuability.csv'), ',')}
HELD = {r['protein']: r for r in tsv(os.path.join(DATA, 'WWOX_pathogenic_missense_classified.csv'), ',')}
def parse(p):
    m = re.match(r'p\.([A-Za-z]{3})(\d+)([A-Za-z]{3})$', p); return T[m.group(1)], int(m.group(2)), T[m.group(3)]
def ddg(p): w, n, mu = parse(p); return SAT[(n-1, w, mu)]          # saturation index is residue number minus one (checked on the held rows)
WINDOW = 0.8
def rule(p):                                                        # catalytic by residue class; else stability if allele ddG >= 0.8; else tolerant/other
    n = parse(p)[1]
    if RES[n]['class'].startswith('catalytic'): return 'catalytic/active-site'
    return 'stability (rescuable window)' if ddg(p) >= WINDOW else 'tolerant/other'
# the rule must reproduce every one of the 13 held allele rows
for p, r in HELD.items():
    assert abs(ddg(p) - float(r['ddG'])) < 1e-9 and rule(p) == r['class'], p
print("rule check: reproduces all", len(HELD), "held allele rows (ddG exactly; class exactly)")

B = tsv(os.path.join(HERE, 'ADV-659_setB_families.tsv'))
A = tsv(os.path.join(HERE, 'ADV-616_families.tsv'))
def alleles(r):
    """-> list of allele descriptors, one per allele; each ('MIS', p.) or (class, None); B09 and B16/B18 handled as candidate sets."""
    out = []
    for a, c in ((r['allele_1'], r['class_1']), (r['allele_2'], r['class_2'])):
        m = re.search(r'p\.[A-Za-z]{3}\d+[A-Za-z]{3}', a)
        out.append(('MIS', m.group(0)) if c == 'MIS' and m else (c, None))
    return out
CAND = {'B09': ['p.Thr358Ile', 'p.Lys200Glu', 'p.Gln230Pro']}      # three listed, two true (pair unresolvable)
SECOND_UNSTATED = {'B16', 'B18'}

# --- allele table -------------------------------------------------------------------------
alle = collections.OrderedDict()
for r in B:
    for p in [x[1] for x in alleles(r) if x[0] == 'MIS' and x[1]] + CAND.get(r['fam_id'], []):
        alle.setdefault(p, []).append(r['fam_id'])
print(f"\ndistinct missense alleles in set B: {len(alle)}; in the held 13-allele classification: {sum(1 for p in alle if p in HELD)}")
print(f"{'allele':14s} {'held?':6s} {'ddG':>6s} {'residue class':30s} {'rule class':30s} families")
for p, f in alle.items():
    n = parse(p)[1]
    print(f"{p:14s} {'yes' if p in HELD else 'no':6s} {ddg(p):6.2f} {RES[n]['class']:30s} {rule(p):30s} {','.join(f)}")

# --- reach restricted to a class ----------------------------------------------------------
def fam_cands(r):
    """list of candidate (allele1, allele2) classes: each allele is 'class:<label>' or ('MIS', p)"""
    fid = r['fam_id']
    if fid in CAND:
        return [(('MIS', a), ('MIS', b)) for a, b in itertools.combinations(CAND[fid], 2)]
    al = alleles(r)
    if fid in SECOND_UNSTATED: return [(al[0], ('UNK', None))]
    return [tuple(al)]
def restricted(pred_allele, fams, held_only=False):
    """pred_allele(allele)->True if the allele is in the restricted class; UNK -> None.  Returns lower/upper any and both counts."""
    out = [0, 0, 0, 0]; cnt = 0
    for r in fams:
        anyv = []; bothv = []
        for al in fam_cands(r):
            v = [pred_allele(a) for a in al]
            anyv.append(True if True in v else (None if None in v else False))
            bothv.append(False if False in v else (None if None in v else True))
        out[0] += all(x is True for x in anyv); out[1] += any(x is not False for x in anyv)
        out[2] += all(x is True for x in bothv); out[3] += any(x is not False for x in bothv)
    return out
def make_pred(cls_set, held_only):
    def f(a):
        if a[0] == 'UNK': return None
        if a[0] != 'MIS': return False                                   # null-like or in-frame: outside the substitution triage
        p = a[1]
        if held_only and p not in HELD: return None                       # allele absent from the held triage = unknown, not 'no'
        c = HELD[p]['class'] if (held_only and p in HELD) else rule(p)
        return c in cls_set
    return f
STAB = {'stability (rescuable window)'}; NOTCAT = {'stability (rescuable window)', 'tolerant/other'}
nB = len(B)
print(f"\n== SET B ({nB} families): protein-directed, substitution alleles only. Cells: any lower-upper | both lower-upper")
rowsB = [('(ADV-659) missense, no class restriction', lambda a: a[0] == 'MIS' or (a[0] == 'UNK' and None), None)]
for lab, ps in (('stability window, held classification only (allele absent = unknown)', make_pred(STAB, True)),
                ('stability window, rule-extended to every allele', make_pred(STAB, False)),
                ('not catalytic (stability or tolerant/other), rule-extended', make_pred(NOTCAT, False)),
                ('tolerant/other, rule-extended (questions, not reach)', make_pred({'tolerant/other'}, False)),
                ('catalytic/active-site, rule-extended', make_pred({'catalytic/active-site'}, False))):
    rowsB.append((lab, ps, None))
for lab, ps, _ in rowsB:
    a0, a1, b0, b1 = restricted(ps, B)
    print(f"{lab:68s} any {a0:>2d}-{a1:<2d} | both {b0:>2d}-{b1:<2d}   (of {nB}; any lower {fmt(a0,nB)}, both lower {fmt(b0,nB)})")

# --- on the resolved 72: A contributes only in-frame deletions, which the triage does not cover ---
nA = len(A); nin = sum(1 for r in A if 'DEL_IF' in (r['class_1'], r['class_2']) or 'DUP_IF' in (r['class_1'], r['class_2']))
print(f"\nSET A ({nA} families): families with a substitution allele: 0; families with an in-frame deletion/duplication allele (outside the substitution triage): {nin}")
a0, a1, b0, b1 = restricted(make_pred(STAB, False), B)
n72 = nA + nB
print(f"RESOLVED {n72}: stability-window protein-directed, rule-extended: any {a0}-{a1}/{n72} ({fmt(a0,n72)} lower), both {b0}-{b1}/{n72} ({fmt(b0,n72)} lower)")
a0h, a1h, b0h, b1h = restricted(make_pred(STAB, True), B)
print(f"RESOLVED {n72}: held classification only: any {a0h}-{a1h}/{n72}, both {b0h}-{b1h}/{n72}")
print(f"residual outside the triage on the 72: {nin} in-frame families of A + 1 in-frame family of B (B02) + B30 start-loss allele + 2 unstated second alleles")

# --- coverage statement ------------------------------------------------------------------
fam_any_held = sum(1 for r in B if any(a[0] == 'MIS' and a[1] in HELD for al in fam_cands(r) for a in al))
print(f"\ncoverage: set B families with >=1 missense allele present in the held 13-allele classification: {fam_any_held}/{nB}")
print("families with BOTH missense alleles present in the held classification:",
      sum(1 for r in B if all((a[0] == 'MIS' and a[1] in HELD) for a in fam_cands(r)[0]) and r['fam_id'] not in CAND))

# --- lineage-collapsed (same groups as ADV-659), lower-upper over the choice of representative --------------------
GROUPS = {'Q230P-Italy': ['B19', 'B20'], 'Q230P-France': ['B03', 'B09'], 'Q230P-North-Africa': ['B10', 'B21'],
          'L239R-Turkey': ['B15', 'B16', 'B17', 'B18', 'B28']}
byid = {r['fam_id']: r for r in B}
ing = {m for g in GROUPS.values() for m in g}
units = [[byid[m] for m in g] for g in GROUPS.values()] + [[r] for r in B if r['fam_id'] not in ing]
print(f"\n== lineage-collapsed set B: {len(units)} lineages (lower-upper over the representative chosen per lineage)")
for lab, ps in (('missense, no class restriction', lambda a: a[0] == 'MIS' or (a[0] == 'UNK' and None)),
                ('stability window, rule-extended', make_pred(STAB, False))):
    t = [0, 0, 0, 0]
    for u in units:
        rs = [restricted(ps, [r]) for r in u]
        t[0] += min(x[0] for x in rs); t[1] += max(x[1] for x in rs); t[2] += min(x[2] for x in rs); t[3] += max(x[3] for x in rs)
    print(f"{lab:40s} any {t[0]}-{t[1]}/{len(units)} | both {t[2]}-{t[3]}/{len(units)}")
