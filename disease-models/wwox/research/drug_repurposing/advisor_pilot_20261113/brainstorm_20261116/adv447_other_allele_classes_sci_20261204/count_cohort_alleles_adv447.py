#!/usr/bin/env python3
"""ADV-447: allele-type tally from the held per-patient table of Piard 2019 (PMID 30356099,
Supplementary Table 1, held text conversion). Output is AGGREGATE ONLY: counts of alleles by
consequence keyword; no patient number, no row, no variant-to-patient link is printed.
Usage: python3 -I count_cohort_alleles_adv447.py <PMID30356099_supp1.txt>
"""
import re, sys, collections

rows = collections.defaultdict(dict)
for line in open(sys.argv[1], encoding='utf-8'):
    m = re.match(r'Patient (\d+) \| ([^:]+): (.*)$', line.rstrip('\n'))
    if m:
        rows[m.group(2).strip()][int(m.group(1))] = m.group(3).strip()
print('field labels containing "mut" or "geno" or "variant":', [k for k in rows if re.search(r'mut|geno|variant', k, re.I)])
lab = [k for k in rows if re.search(r'^mutation', k, re.I)][0]
mut = rows[lab]
print('patients with a row in this field:', len(mut))

def alleles(s):
    s = s.strip()
    if s.upper() == 'NA' or not s:
        return None
    if s.lower().startswith('homozygous'):
        return [s, s]
    parts = [p.strip() for p in s.split(' / ')]
    return parts * 2 if len(parts) == 1 else parts

def kind(a):
    l = a.lower()
    if 'missense' in l: return 'missense'
    if 'out of frame' in l or 'out-of-frame' in l: return 'out-of-frame deletion/dup'
    if 'in frame' in l or 'in-frame' in l:
        if re.search(r'exon', l): return 'in-frame exon-level event'
        return 'in-frame other'
    if 'stop' in l or 'nonsense' in l: return 'stop gained'
    if 'splice' in l: return 'splice site'
    if 'frameshift' in l or 'frame shift' in l or 'fs' in l: return 'frameshift'
    if 'start' in l or 'initiation' in l or 'met1' in l.replace(' ', ''): return 'start loss'
    if 'exon' in l and 'del' in l: return 'exon deletion'
    return 'other/unparsed'

c = collections.Counter(); n_alleles = 0; no_geno = 0; hom_entries = 0
unparsed = []
for p, s in mut.items():
    a = alleles(s)
    if a is None:
        no_geno += 1; continue
    if s.lower().startswith('homozygous'): hom_entries += 1
    for x in a:
        k = kind(x)
        c[k] += 1; n_alleles += 1
        if k == 'other/unparsed': unparsed.append(re.sub(r'[A-Za-z]+\d+[A-Za-z]*', 'X', x)[:60])
print('patients without a printed genotype:', no_geno, '| patients with genotype:', len(mut) - no_geno,
      '| of which homozygous entries (allele counted twice):', hom_entries)
print('alleles counted (two per patient):', n_alleles)
for k, v in c.most_common():
    print('  %-30s %3d' % (k, v))
print('unparsed strings (variant letters masked):', unparsed[:6])
