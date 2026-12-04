#!/usr/bin/env python3
"""ADV-447: classify the held ClinVar gene-level extract (1,327 records, WWOX[gene]) by
consequence type, to size the OTH column of the ADV-423 matrix.

Gene-level record counts only. ClinVar records are VARIANT RECORDS, not patients and not
published alleles; one record can stand for many patients and many records for none.
No record accession, individual or submitter is printed except where --list is asked for
a type, and then only the HGVS title (a public variant name), never a case identifier.

Usage: python3 -I classify_clinvar_oth_adv447.py <path to WWOX_clinvar_all_variants.csv> [--list TYPE]
Rules are fixed in this file (hierarchical, first match wins) and were written before any
count was read (PREDICTIONS_ADV447_FIXED_BEFORE_COUNTING.md).
"""
import csv, re, sys, collections

path = sys.argv[1]
want = sys.argv[sys.argv.index('--list') + 1] if '--list' in sys.argv else None
rows = list(csv.DictReader(open(path)))

def band(cls):
    c = cls.strip()
    if c in ('Pathogenic', 'Likely pathogenic', 'Pathogenic/Likely pathogenic'):
        return 'P/LP'
    if c == 'Uncertain significance':
        return 'VUS'
    if c in ('Benign', 'Likely benign', 'Benign/Likely benign'):
        return 'B/LB'
    if c.startswith('Conflicting'):
        return 'CONFL'
    return 'other/none'

CANON = re.compile(r'c\.\d+[+-][12](?!\d)')           # +1,+2,-1,-2 (single position or start of range)

def cdna_of(r):
    t = r['title']
    m = re.search(r'\):(c\.[^ ]+)', t)
    return m.group(1) if m else ''

def classify(r):
    t, vt, prot = r['title'], r['variant_type'], r['protein']
    c = cdna_of(r)
    # copy-number records and translocation / complex (no HGVS c.)
    if vt in ('copy number gain', 'copy number loss'):
        return 'CNV gain' if vt.endswith('gain') else 'CNV loss'
    if vt == 'Translocation':
        return 'translocation'
    if not c:
        if vt == 'Inversion':
            return 'inversion (genomic)'
        return 'no c. HGVS (' + vt + ')'
    # start loss: any change touching c.1..c.3
    m = re.match(r'c\.([123])(?:_|[ACGT]>|del|dup|ins|$)', c)
    if m or re.match(r'c\.[123]_\d+', c):
        return 'start-loss / initiation codon'
    if prot and ('Met1' in prot or 'Met?' in prot or prot.endswith('?')):
        return 'start-loss / initiation codon'
    if c.startswith('c.-'):
        return "5' UTR"
    if c.startswith('c.*'):
        return "3' UTR"
    # frameshift / stop (protein text), then in-frame by protein text
    if 'fs' in prot:
        return 'frameshift'
    if 'Ter' in prot or '*' in prot:
        return 'nonsense'
    if re.search(r'p\.[A-Za-z]{3}\d+_?[A-Za-z]{0,3}\d*(del|dup|ins|delins)', prot):
        return 'in-frame del/dup/ins (protein-level)'
    # intronic and splice
    if re.search(r'c\.\d+[+-]\d+', c) or re.search(r'c\.\d+_\d+[+-]\d+', c):
        if CANON.search(c):
            return 'canonical splice (+/-1,2)'
        m2 = re.search(r'c\.\d+([+-])(\d+)', c)
        k = int(m2.group(2)) if m2 else 99
        sgn = m2.group(1) if m2 else '+'
        if (sgn == '+' and 3 <= k <= 6) or (sgn == '-' and k == 3):
            return 'near-splice intronic (+3..+6, -3)'
        if (sgn == '+' and k > 6) or (sgn == '-' and k > 3):
            return 'deeper intronic'
        return 'intronic other'
    # coding: synonymous (p.X=), missense, otherwise
    if prot.endswith('=') or re.search(r'\(p\.[A-Za-z]{3}\d+=\)', t):
        return 'synonymous'
    if re.search(r'p\.[A-Za-z]{3}\d+[A-Za-z]{3}$', prot):
        return 'missense'
    if re.search(r'(del|dup|ins|inv)', c):
        return 'coding del/dup/ins/inv without protein text'
    if not prot and re.search(r'c\.\d+[ACGT]>[ACGT]', c):
        return 'coding SNV without protein text'
    return 'unclassified'

table = collections.defaultdict(collections.Counter)
listing = []
for r in rows:
    k = classify(r)
    b = band(r['classification'])
    table[k][b] += 1
    table[k]['ALL'] += 1
    if want and k == want:
        listing.append((b, r['title']))

cols = ['P/LP', 'VUS', 'CONFL', 'B/LB', 'other/none', 'ALL']
print('records', len(rows))
print('%-48s' % 'type' + ''.join('%8s' % c for c in cols))
for k in sorted(table, key=lambda z: -table[z]['ALL']):
    print('%-48s' % k + ''.join('%8d' % table[k][c] for c in cols))
tot = collections.Counter()
for k in table:
    for c in cols:
        tot[c] += table[k][c]
print('%-48s' % 'TOTAL' + ''.join('%8d' % tot[c] for c in cols))
if want:
    print('\n--list', want)
    for b, t in sorted(listing):
        print(b, '|', t)
