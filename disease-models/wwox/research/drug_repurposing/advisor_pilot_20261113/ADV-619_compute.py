#!/usr/bin/env python3
"""ADV-619: recompute ADV-616 / ADV-617 shares on the enlarged table.
Inputs: ADV-619_families_enlarged.tsv (this folder) and the NM_016373.4 GenBank record
(fetched from NCBI nuccore by the script if not given as argv[1]).  Public data only.
Run:  python3 -I ADV-619_compute.py [NM_016373.4.gb]
"""
import csv, math, re, sys, os, urllib.request, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, 'ADV-619_families_enlarged.tsv')), delimiter='\t'))

def wilson(k, n, z=1.959964):
    if n == 0: return (float('nan'),)*2
    p = k/n; d = 1+z*z/n
    c = (p+z*z/(2*n))/d; h = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return 100*(c-h), 100*(c+h)
def fmt(k, n):
    lo, hi = wilson(k, n); return f"{k}/{n} = {100*k/n:.1f}% (CI {lo:.1f}-{hi:.1f})"

NS = lambda r: 'NS' in (r['class_1'], r['class_2'])
SP = lambda r: 'SPL' in (r['class_1'], r['class_2'])
INFR = lambda r: bool({r['class_1'], r['class_2']} & {'DEL_IF', 'DUP_IF'})
def cells(S):
    c = {'only NS': 0, 'only SPL': 0, 'both': 0, 'neither': 0}
    for r in S:
        a, b = NS(r), SP(r)
        c['both' if a and b else 'only NS' if a else 'only SPL' if b else 'neither'] += 1
    return c
def report(label, S):
    n = len(S); ns = sum(NS(r) for r in S); sp = sum(SP(r) for r in S)
    c = cells(S)
    print(f"{label:46s} n={n:3d} | NS {fmt(ns,n)} | SPL {fmt(sp,n)} | cells {c['only NS']}/{c['only SPL']}/{c['both']}/{c['neither']}")
    return ns, sp, n

old = [r for r in rows if r['set'] == 'ADV-616']
newc = [r for r in rows if r['set'] == 'ADV-619' and r['lof_status'] == 'LoF' and r['count_status'] == 'counted']
allc = old + newc
print('old rows', len(old), '| new counted LoF/LoF', len(newc), '| merged rows', sum(r['count_status'].startswith('merged') for r in rows),
      '| new non-LoF counted', sum(r['set']=='ADV-619' and r['lof_status'] in ('non_LoF','LoF_noncanonical') and r['count_status']=='counted' for r in rows))
print('\n== main denominators (disjoint cells = only NS / only SPL / both / neither)')
report('ADV-616 original (42)', old)
report('new families only', newc)
report('ENLARGED main', allc)
# strict: drop DEL_IF/DUP_IF families
report('old strict (35)', [r for r in old if not INFR(r)])
report('ENLARGED strict (drop in-frame del/dup)', [r for r in allc if not INFR(r)])
# strict-34: also drop F34 (out-of-frame duplication)
report('old strict-34', [r for r in old if not INFR(r) and r['fam_id'] != 'F34'])
report('ENLARGED strict-34', [r for r in allc if not INFR(r) and r['fam_id'] != 'F34'])
# lineage collapsed
col_old = {'F04','F05'}   # c.606-1G>A Saudi x2 (ADV-616 lineage rule)
def collapse(S):
    out = []
    seen = set()
    groups = [{'F04','F05','N08'}, {'F23','F24'}, {'F27','F28','F31','N12','N13'} - {'N12','N13'}, {'F21','F40'}, {'N12','N13'}]
    # ADV-616 groups: c.606-1G>A Saudi x2; c.517-2A>G Yemenite x2; c.790C>T Sicily/Italy x3; c.790C>T India x2.
    # ADV-619 additions: N08 joins the Saudi c.606-1G>A group; N12+N13 (Turkey R264*) collapse into one.
    gmap = {}
    for g in groups:
        for m in g: gmap[m] = frozenset(g)
    for r in S:
        g = gmap.get(r['fam_id'])
        if g is None: out.append(r)
        elif g not in seen: seen.add(g); out.append(r)
    return out
report('old lineage-collapsed (37)', collapse(old))
report('ENLARGED lineage-collapsed', collapse(allc))
report('ENLARGED, phenotype-stated only (drop WH11-13)', [r for r in allc if r['fam_id'] not in ('N03','N04','N05')])
report('ENLARGED, merge_candidates folded', [r for r in allc if r['fam_id'] not in ('N08','N13')])
# if the two probable-reuse merges were instead independent
extra = [r for r in rows if r['fam_id'] in ('M01', 'M02')]
report('ENLARGED, if M01+M02 were independent', allc + extra)
# adversarial: ADV-616 set C and unresolved cannot be added; show worst cases for the new rows
print('\n== leave-one-source-out (new sources), ENLARGED main')
srcs = sorted({r['pmid'] for r in newc})
for p in srcs:
    S = [r for r in allc if r['pmid'] != p]
    nm = [r['source'] for r in newc if r['pmid'] == p][0]
    ns = sum(NS(r) for r in S); sp = sum(SP(r) for r in S); n = len(S)
    print(f"  drop {p:9s} {nm[:34]:34s} n={n} NS {100*ns/n:.1f}% SPL {100*sp/n:.1f}%")
print('\n== class tabulation of alleles in the ENLARGED main set (homozygotes count twice)')
cnt = {}
for r in allc:
    for k in ('class_1', 'class_2'): cnt[r[k]] = cnt.get(r[k], 0)+1
print(dict(sorted(cnt.items())), 'total alleles', sum(cnt.values()))

# --- stop codon computation on NM_016373.4
gb = sys.argv[1] if len(sys.argv) > 1 else None
if gb is None:
    u = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_016373.4&rettype=gb&retmode=text"
    g = urllib.request.urlopen(u, timeout=60).read().decode()
else: g = open(gb).read()
m = re.search(r'CDS\s+(\d+)\.\.(\d+)', g); a, b = int(m.group(1)), int(m.group(2))
seq = ''.join(re.findall(r'[acgt]+', g.split('ORIGIN')[1])).upper(); cds = seq[a-1:b]
assert len(cds) == 1245 and cds[:3] == 'ATG' and cds[-3:] == 'TAA'
ex_end = [107, 172, 230, 409, 516, 605, 791, 1056, 10**6]
exon = lambda c: next(i+1 for i, e in enumerate(ex_end) if c <= e)
def stop(c, base):
    cod = (c-1)//3; pos = (c-1) % 3; s = cds[cod*3:cod*3+3]; new = s[:pos]+base+s[pos+1:]
    return cod+1, s, new, exon(c), 1056-(cod*3+3)   # nt from stop's 3' end to last junction (positive = upstream)
print('\n== new nonsense alleles, computed on NM_016373.4')
for lab, c, base in [('c.1060C>T p.Gln354Ter', 1060, 'T'), ('c.1114G>T p.Gly372Ter', 1114, 'T'), ('c.790C>T p.Arg264Ter', 790, 'T')]:
    cod, s, new, e, d = stop(c, base)
    print(f"  {lab}: codon {cod} {s}->{new}, exon {e}, nt to last junction {d}")
print('\n== codon checks for new missense alleles')
for lab, c, base in [('c.911C>A Ser304Tyr', 911, 'A'), ('c.716T>G Leu239Arg', 716, 'G'), ('c.711C>G Phe237Leu', 711, 'G'), ('c.403G>C Gly135Arg', 403, 'C'),
                     ('c.140C>G Pro47Arg', 140, 'G'), ('c.754C>G Pro252Ala', 754, 'G'), ('c.844C>G Pro282Ala', 844, 'G'), ('c.35C>T Thr12Met', 35, 'T'), ('c.946G>C Val316Leu', 946, 'C'),
                     ('c.1063G>C Gly355Arg', 1063, 'C'), ('c.889G>T (NM_016373.4 base is A)', 889, 'T')]:
    cod, s, new, e, d = stop(c, base); print(f"  {lab}: codon {cod} {s}->{new}, base at c.{c} = {cds[c-1]}")
