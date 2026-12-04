#!/usr/bin/env python3
"""ADV-453: extent of the 16 ClinVar P/LP records that ADV-447 placed in types T3 (8: intragenic
deletion or duplication, no whole coding exon) and T4 (8: deletion that includes the last exon) against
the exon map and the canonical splice dinucleotides. Reads the held gene-level extract only.

Record selection: the 16 titles are those printed by classify_clinvar_oth_v2_adv447.py --plp-oth
(OUTPUT in adv447 folder; selection string below is a substring of the ClinVar title, P/LP only).
Exon map (GRCh38, plus strand, NM_016373.4): copied from classify_clinvar_oth_v2_adv447.py (derived there
from the held records' own start column); GRCh37 ranges are lowered by 33,897 (ADV-447, checked there on
two exon flanks). Gene end: 79,212,300 = the last 3' UTR position of the extract (ADV-447 GENE38).
Uncertain outer ends "(?_a)_(b_?)" are reported as the certain core a..b; the true deletion is at least
the core and may be larger.

Usage: python3 -I extent_t3_t4_adv453.py <WWOX_clinvar_all_variants.csv>
"""
import csv
import sys

EX = [('E1', 1, 107, 78099779, 78099885), ('E2', 108, 172, 78108423, 78108487),
      ('E3', 173, 230, 78109778, 78109835), ('E4', 231, 409, 78114976, 78115154),
      ('E5', 410, 516, 78164183, 78164289), ('E6', 517, 605, 78386860, 78386948),
      ('E7', 606, 791, 78424870, 78425055), ('E8', 792, 1056, 78432488, 78432752),
      ('E9', 1057, 1245, 79211608, 79211796)]
GENE_END = 79212300
LIFT = 33897
PLP = ('Pathogenic', 'Likely pathogenic', 'Pathogenic/Likely pathogenic')

T3 = ['NM_016373.4(WWOX):c.605_605+3del', 'NC_000016.9:g.(?_78148926)_(78166880_?)del',
      'chr16:78458774-78463512', 'chr16:78272827-78367613', 'NC_000016.9:g.(?_78352643)_(78420837_?)dup',
      'NM_016373.4(WWOX):c.409_409+14del', 'chr16:78308767-78371608',
      'NM_016373.4(WWOX):c.516+62335_517-3413del']
T4 = ['NC_000016.10:g.(?_79103200)_(79402155_?)del', 'chr16:79172680-79271549', 'NC_000016.9:g.(?_78458747)_(79245693_?)del',
      'NC_000016.9:g.(?_78420737)_(81991603_?)del', 'NC_000016.10:g.(?_78278583)_(80589366_?)del',
      'NC_000016.10:g.(?_79211588)_(79211816_?)del', 'chr16:78704275-87819342', 'chr16:78790450-83255421']


def c_to_g(pos, off):
    """c. position (+offset) on the plus strand to GRCh38 (exon boundaries only)."""
    for _n, cs, ce, gs, ge in EX:
        if cs <= pos <= ce:
            return gs + (pos - cs) + off
    raise ValueError(pos)


def c_edge(s):
    """parse c.A, c.A+n, c.A-n into GRCh38."""
    import re
    m = re.fullmatch(r'(\d+)([+-]\d+)?', s)
    base = int(m.group(1))
    off = int(m.group(2)) if m.group(2) else 0
    # +off from an exon end, -off from an exon start: use the exon the base belongs to
    return c_to_g(base, off)


def interval(title):
    import re
    m = re.search(r'c\.(\d+(?:[+-]\d+)?)_(\d+(?:[+-]\d+)?)del', title)
    if m and 'NM_016373' in title:
        return c_edge(m.group(1)), c_edge(m.group(2)), 'c.'
    m = re.search(r'\(\?_(\d+)\)_\((\d+)_\?\)', title)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return (a - LIFT, b - LIFT, 'core, GRCh37 lowered') if 'NC_000016.9' in title else (a, b, 'core, GRCh38')
    m = re.search(r'chr16:(\d+)-(\d+)', title)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return (a - LIFT, b - LIFT, 'range, GRCh37 lowered') if 'GRCh37' in title else (a, b, 'range, GRCh38')
    raise ValueError(title)


def describe(a, b):
    touched, whole, part = [], [], []
    don_acc = []
    for n, cs, ce, gs, ge in EX:
        if b < gs or a > ge:
            continue
        ov = min(b, ge) - max(a, gs) + 1
        (whole if (a <= gs and b >= ge) else part).append((n, ov, ge - gs + 1))
        touched.append(n)
    for n, cs, ce, gs, ge in EX:
        for lab, lo, hi in (('donor+1/+2 of %s' % n, ge + 1, ge + 2), ('acceptor-2/-1 of %s' % n, gs - 2, gs - 1)):
            if n == 'E9' and lab.startswith('donor'):
                continue
            if n == 'E1' and lab.startswith('acceptor'):
                continue
            if not (b < lo or a > hi):
                don_acc.append(lab)
    return whole, part, don_acc


rows = list(csv.DictReader(open(sys.argv[1])))
for tname, keys in (('T3', T3), ('T4', T4)):
    print('=== %s (%d records expected)' % (tname, len(keys)))
    seen = 0
    for k in keys:
        hits = [r for r in rows if k in r['title'] and r['classification'] in PLP]
        if len(hits) != 1:
            print('  !! %s -> %d P/LP hits' % (k, len(hits)))
        for r in hits:
            seen += 1
            a, b, how = interval(r['title'])
            whole, part, da = describe(a, b)
            past = max(0, b - GENE_END)
            cls = []
            if whole:
                cls.append('WHOLE exon(s): ' + ','.join(w[0] for w in whole))
            if part:
                cls.append('PART of exon(s): ' + ','.join('%s %d/%d nt' % p for p in part))
            if da:
                cls.append('splice dinucleotide: ' + '; '.join(da))
            if not cls:
                cls.append('purely intronic core')
            print('  %s | %s | span %d bp (%s) | %s | beyond gene end: %d bp | %s | %s' % (
                r['accession'], r['title'][:62], b - a + 1, how, ' ; '.join(cls), past,
                r['classification'], r['review_status'][:34]))
    print('  records listed:', seen)
