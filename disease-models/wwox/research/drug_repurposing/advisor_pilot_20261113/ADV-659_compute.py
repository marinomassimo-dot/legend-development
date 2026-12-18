#!/usr/bin/env python3
"""ADV-659: modality reach on the resolved set B family table (and, as secondary views, on set B plus the
ADV-619 non-LoF families, and on A+B).  Public data only; stdlib only.
Run:  python3 -I ADV-659_compute.py        (reads the three TSVs in this folder; writes nothing)
Rule: unit = independent family (ADV-616 count rule).  'any' = at least one allele in the class;
'both' = every allele in the class.  A family whose second allele is not stated has a lower bound
(unknown allele counted as outside the class) and an upper bound (counted as inside)."""
import csv, math, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
def tsv(n): return list(csv.DictReader(open(os.path.join(HERE, n)), delimiter='\t'))
def wilson(k, n, z=1.959964):
    if n == 0: return (float('nan'),) * 2
    p = k / n; d = 1 + z*z/n; c = (p + z*z/(2*n)) / d
    h = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return (c-h, c+h)
def fmt(k, n):
    lo, hi = wilson(k, n); return f"{k}/{n} ({max(0,100*lo):.0f}-{min(100,100*hi):.0f}%)"

# --- class vocabulary -------------------------------------------------------
MAP619 = {'missense':'MIS','NS':'PTC_NS','FS':'PTC_FS','SPL':'SPL_CAN','SPL_nc':'SPL_NONCAN','SPL_deep':'SPL_NONCAN',
          'DEL_OOF':'DEL_OOF','DEL_IF':'DEL_IF','DUP_IF':'DEL_IF','DEL':'DEL_NS','DUP_OOF':'DEL_OOF'}
MAP616 = {'NS':'PTC_NS','FS':'PTC_FS','SPL':'SPL_CAN','DEL':'DEL_NS','DEL_IF':'DEL_IF','DUP_IF':'DEL_IF','DEL_OOF':'DEL_OOF','DUP_OOF':'DEL_OOF'}
CLASSES = {
 'protein-directed, missense only':       lambda c: c == 'MIS',
 'protein-directed, missense or in-frame': lambda c: c in ('MIS', 'DEL_IF'),
 'readthrough-reachable (nonsense only)':  lambda c: c == 'PTC_NS',
 'NMD-modulating (nonsense or frameshift)': lambda c: c in ('PTC_NS', 'PTC_FS'),
 'RNA-level splice, canonical +-1/+-2':    lambda c: c == 'SPL_CAN',
 'RNA-level splice, non-canonical':        lambda c: c == 'SPL_NONCAN',
 'start-loss':                             lambda c: c == 'START',
}
NULLLIKE = {'PTC_NS','PTC_FS','SPL_CAN','DEL_OOF','DEL_NS','START'}

B = [(r['fam_id'], r['class_1'], r['class_2'], r['pair_status']) for r in tsv('ADV-659_setB_families.tsv')]
E619 = tsv('ADV-619_families_enlarged.tsv')
BPLUS = [(r['fam_id'], MAP619[r['class_1']], MAP619[r['class_2']], 'RESOLVED') for r in E619
         if r['set'] == 'ADV-619' and r['count_status'] == 'counted' and r['lof_status'] in ('non_LoF','LoF_noncanonical')
         and r['fam_id'] != 'P16']
A = [(r['fam_id'], MAP616[r['class_1']], MAP616[r['class_2']], 'RESOLVED') for r in tsv('ADV-616_families.tsv')]

def reach(fams, pred):
    any_lo = any_hi = both_lo = both_hi = 0
    for fid, c1, c2, st in fams:
        u = (st == 'SECOND_ALLELE_UNSTATED')
        i1 = pred(c1); i2 = pred(c2) if not u else None
        any_lo += i1 or bool(i2)
        any_hi += i1 or (i2 is None) or i2
        both_lo += i1 and bool(i2)
        both_hi += i1 and (i2 is None or i2)
    return any_lo, any_hi, both_lo, both_hi

def table(name, fams):
    n = len(fams); nu = sum(1 for f in fams if f[3] == 'SECOND_ALLELE_UNSTATED')
    print(f"\n== {name}: {n} families; second allele unstated in {nu}; class-only pair in {sum(1 for f in fams if f[3]=='CLASS_ONLY')}")
    print(f"{'modality class':45s} {'any-allele (lower)':24s} {'any (upper)':8s} {'both-allele (lower)':24s} both(upper)")
    for lab, p in CLASSES.items():
        al, ah, bl, bh = reach(fams, p)
        print(f"{lab:45s} {fmt(al, n):24s} {ah:<8d} {fmt(bl, n):24s} {bh}")
    print(f"{'gene addition (allele-agnostic)':45s} {fmt(n, n):24s} {n:<8d} {fmt(n, n):24s} {n}  (by construction; says nothing about delivery or efficacy)")

print("ADV-659 modality reach"); 
table('SET B (primary, resolved 30)', B)
table('SET B + ADV-619 non-LoF families (sensitivity; P16 not a DEE family, dropped)', B + BPLUS)
table('A + B resolved biallelic (72; descriptive, A and B differ in ascertainment)', A + B)
table('SET A alone (ADV-616, 42; for comparison)', A)

# --- the N/M subgroup of set B (class statement) ---------------------------------
def nm(c1, c2): return (c1 == 'MIS' and c2 in NULLLIKE) or (c2 == 'MIS' and c1 in NULLLIKE)
nmB = [f[0] for f in B if nm(f[1], f[2])]
print("\nN/M subgroup of set B (one null-like allele + one missense):", len(nmB), nmB)
spl_mis = [f[0] for f in B if 'SPL_CAN' in f[1:3] and 'MIS' in f[1:3]]
print("canonical splice + missense:", spl_mis)
print("MIS/MIS (incl. homozygous):", sum(1 for f in B if f[1] == 'MIS' and f[2] == 'MIS'))
print("missense + in-frame deletion:", [f[0] for f in B if sorted(f[1:3]) == ['DEL_IF','MIS']])
print("MIS/UNRES:", [f[0] for f in B if 'UNRES' in f[1:3]])
# --- splice-annotated missense (prediction only) ----------------------------------
ANNOT = ['B05', 'B08', 'B09', 'B29']   # G137E (HIGH) x2, K200E/T358I (MODERATE), I136V (HIGH): analysis note 2026-09-21
print("families with >=1 splice-risk-annotated missense (annotation only; no RNA outcome measured):", ANNOT, fmt(len(ANNOT), len(B)))
# --- family-level recurrence of protein changes in set B -----------------------------
fam_has = collections.defaultdict(set)
for r in tsv('ADV-659_setB_families.tsv'):
    for a in (r['allele_1'], r['allele_2']):
        if ' p.' in a or a.startswith('p.'):
            fam_has[a.split(' p.')[-1] if ' p.' in a else a].add(r['fam_id'])
print("\nprotein changes carried by more than one family of set B (families, not alleles):",
      sorted(((k, len(v)) for k, v in fam_has.items() if len(v) > 1), key=lambda x: -x[1]))
print("  (B09 lists three missense alleles for one family: its Gln230Pro membership is not resolved)")

# --- lineage-collapsed sensitivity (ADV-616 lineage rule: same allele AND same region -> one lineage) ----
GROUPS = {  # members share a recurrent allele and a region; declared here, not inferred
 'Q230P-Italy': ['B19', 'B20'], 'Q230P-France': ['B03', 'B09'], 'Q230P-North-Africa': ['B10', 'B21'],
 'L239R-Turkey': ['B15', 'B16', 'B17', 'B18', 'B28'],
}
GROUPS_PLUS = dict(GROUPS); GROUPS_PLUS['L239R-Turkey'] = GROUPS['L239R-Turkey'] + ['P09', 'P10', 'P11', 'P12', 'P13']
def collapsed(name, fams, groups):
    byid = {f[0]: f for f in fams}
    ingroup = {m for g in groups.values() for m in g if m in byid}
    singles = [byid[k] for k in byid if k not in ingroup]
    units = [[byid[m] for m in g if m in byid] for g in groups.values()]
    n = len(singles) + len(units)
    print(f"\n== {name}: lineage-collapsed denominator {n} (from {len(fams)}); lower/upper over the choice of representative per lineage")
    print(f"{'modality class':45s} {'any (min-max)':16s} {'both (min-max)':16s}")
    for lab, p in CLASSES.items():
        a0 = a1 = b0 = b1 = 0
        for grp in [[s] for s in singles] + units:
            res = [reach([f], p) for f in grp]
            a0 += min(r[0] for r in res); a1 += max(r[1] for r in res)
            b0 += min(r[2] for r in res); b1 += max(r[3] for r in res)
        print(f"{lab:45s} {a0}-{a1}/{n:<8d} {b0}-{b1}/{n}")
collapsed('SET B', B, GROUPS)
collapsed('SET B + ADV-619 non-LoF', B + BPLUS, GROUPS_PLUS)
