#!/usr/bin/env python3
"""ADV-447 v2: classify the held ClinVar gene-level extract (1,327 WWOX[gene] records) by consequence
type, exon-aware. Replaces run 1 (OUTPUT_CLASSIFY_RUN1_RULES_FLAWED_ADV447.txt), whose rules had
four errors found by reading its listings: (a) 'Met1' matched Met114/Met180 (internal methionines)
as start-loss; (b) a multi-exon deletion c.-366-?_516+?del was binned as 5' UTR; (c) deletions that
end at a canonical donor (c.409_409+14del, c.605_605+3del, c.66_107+82delinsC) were binned deep
intronic; (d) exon-level duplications and deletions given as genomic ranges were not mapped to exons.
ClinVar records are VARIANT RECORDS, not patients and not published alleles.

Exon map (c. numbering, NM_016373.4): E1 1-107, E2 108-172, E3 173-230, E4 231-409, E5 410-516,
E6 517-605, E7 606-791, E8 792-1056, E9 1057-1245 (coding part; 3' UTR follows). GRCh38 exon
coordinates were derived from the held records' own 'start' column (canonical splice records and the
c.1A>C, c.1034C>T, c.1242del records); GRCh37 genomic coordinates are lifted by a constant -33897,
checked on two exon flanks (exon 6 +-20 bp and exon 7-8 span). Usage:
  python3 -I classify_clinvar_oth_v2_adv447.py <csv> [--list TYPE] [--plp]
"""
import csv, re, sys, collections

path = sys.argv[1]
want = sys.argv[sys.argv.index('--list') + 1] if '--list' in sys.argv else None
rows = list(csv.DictReader(open(path)))
PLP = ('Pathogenic', 'Likely pathogenic', 'Pathogenic/Likely pathogenic')

# exons: (name, c_start, c_end, grch38_start, grch38_end)
EX = [
    ('E1', 1, 107, 78099779, 78099885),
    ('E2', 108, 172, 78108423, 78108487),
    ('E3', 173, 230, 78109778, 78109835),
    ('E4', 231, 409, 78114976, 78115154),
    ('E5', 410, 516, 78164183, 78164289),
    ('E6', 517, 605, 78386860, 78386948),
    ('E7', 606, 791, 78424870, 78425055),
    ('E8', 792, 1056, 78432488, 78432752),
    ('E9', 1057, 1245, 79211608, 79211796),
]
LIFT37 = 33897
GENE38 = (78099400, 79212300)   # c.-366 region to end of 3' UTR records (held)

def band(cls):
    c = cls.strip()
    if c in PLP: return 'P/LP'
    if c == 'Uncertain significance': return 'VUS'
    if c in ('Benign', 'Likely benign', 'Benign/Likely benign'): return 'B/LB'
    if c.startswith('Conflicting'): return 'CONFL'
    return 'other/none'

def cdna_of(r):
    m = re.search(r'\):(c\.[^ ]+)', r['title']) or re.search(r'^NM_[0-9.]+:(c\.[^ ]+)', r['title'])
    return m.group(1) if m else ''

def cpos(tok):
    """c. endpoint -> float on the linear scale (intron after N = N+0.5, before N = N-0.5); None if unparseable."""
    tok = tok.strip('()?')
    m = re.match(r'^(-?\d+|\*\d+)([+-]\d+)?$', tok)
    if not m: return None
    base = m.group(1)
    if base.startswith('*'): base = 1246 + int(base[1:])
    base = int(base)
    if m.group(2):
        return base + 0.5 if m.group(2)[0] == '+' else base - 0.5
    return float(base)

def covered_exons_from_c(c):
    m4 = re.match(r'c\.\(([^_)]+)_([^_)]+)\)_\(([^_)]+)_([^_)]+)\)(del|dup|delins)', c)
    if m4:   # uncertain-end notation: use the inner (certain) core b..c
        a, b = cpos(m4.group(2)), cpos(m4.group(3))
        if a is None or b is None: return None
        return [e[0] for e in EX if a <= e[1] and b >= e[2]], m4.group(5)
    m = re.match(r'c\.\(?([^_)]+)\)?_\(?([^_)]+)\)?(del|dup|delins)', c.replace('(?_', '(').replace('_?)', ')'))
    if not m: return None
    a, b = cpos(m.group(1)), cpos(m.group(2))
    if a is None or b is None: return None
    return [e[0] for e in EX if a <= e[1] and b >= e[2]], m.group(3)

def covered_exons_from_g(t):
    """genomic title: take first and last defined coordinates, lift GRCh37 if NC_000016.9."""
    nums = [int(x) for x in re.findall(r'(?<![0-9])(\d{5,8})(?![0-9])', t) if int(x) >= 50000]   # drops the accession number 000016
    if len(nums) < 2: return None
    lo, hi = min(nums), max(nums)
    if 'NC_000016.9' in t or 'GRCh37' in t:
        lo -= LIFT37; hi -= LIFT37
    kind = 'del' if 'del' in t or 'x1' in t or 'x0' in t else ('dup' if ('dup' in t or 'x3' in t or 'x4' in t) else '?')
    return lo, hi, [e[0] for e in EX if lo <= e[3] and hi >= e[4]], kind

def exon_label(kd, ex):
    """label for a whole-exon deletion/duplication; terminal exons make a frame statement meaningless."""
    e1, e9 = 'E1' in ex, 'E9' in ex
    if e1 and kd == 'deletion':
        return 'exon-level deletion [includes exon 1: start codon removed]'
    if e9 and kd == 'deletion':
        return 'exon-level deletion [includes last exon: stop codon and 3 prime end removed]'
    if e1 or e9:
        return 'exon-level duplication [includes a terminal exon: frame not stated]'
    fr = 'in-frame by exon content' if frame(ex) == 0 else 'out-of-frame by exon content'
    return 'exon-level ' + kd + ' [' + fr + ']'

def frame(exons):
    n = 0
    for e in EX:
        if e[0] in exons:
            n += (e[2] - e[1] + 1)
    return n % 3

def exon_set_label(exons):
    if not exons: return 'no whole exon'
    return '+'.join(exons)

OVERRIDE = {   # hand corrections after reading the listings (documented in the RESULT file)
    'NM_016373.3(WWOX):c.-366-?_516+?del': ('exon-level deletion [includes exon 1: start codon removed]', 'E1+E2+E3+E4+E5'),
    'NM_016373.4(WWOX):c.66_107+82delinsC': ('canonical splice (incl. small del touching donor/acceptor)', ''),
}

def classify(r):
    t, vt, prot = r['title'], r['variant_type'], r['protein']
    if t in OVERRIDE: return OVERRIDE[t]
    c = cdna_of(r)
    if vt == 'Translocation': return ('translocation', '')
    if 'Single allele' in t or 'Multiple alleles' in t or t.strip() == '':
        return ('title uninformative ("Single allele"/"Multiple alleles")', '')
    if vt in ('copy number gain', 'copy number loss', 'Deletion', 'Duplication', 'Indel', 'Inversion') and not c:
        g = covered_exons_from_g(t)
        if g is None:
            return ('genomic record, extent not parsed', '')
        lo, hi, ex, kind = g
        kind = {'copy number gain': 'dup', 'Duplication': 'dup', 'copy number loss': 'del', 'Deletion': 'del'}.get(vt, kind)
        whole = lo <= GENE38[0] and hi >= GENE38[1]
        out_of_gene = hi < GENE38[0] or lo > GENE38[1]
        if out_of_gene: return ('genomic, outside gene', '')
        if whole:
            return ('whole-gene or larger ' + ('deletion' if kind == 'del' else 'gain (dup); P/LP label not WWOX-specific'), '')
        if not ex:
            return ('intragenic ' + ('deletion' if kind == 'del' else 'duplication') + ', no whole exon', '')
        return (exon_label('deletion' if kind == 'del' else 'duplication', ex), exon_set_label(ex))
    if not c:
        return ('no c. HGVS (' + vt + ')', '')
    # exon-level or intragenic del/dup given in c. notation with intron offsets
    if re.search(r'(del|dup|delins)', c) and ('_' in c) and re.search(r'[+-]\d', c) and not re.search(r'p\.', prot or 'x'):
        g = covered_exons_from_c(c)
        if g:
            ex, kind = g[0], g[1]
            kd = 'deletion' if kind in ('del', 'delins') else 'duplication'
            # a deletion that ends inside +1..+2 of a donor or starts inside -1..-2 of an acceptor is splice-site
            if not ex:
                if re.search(r'[+-][12](_|$)', c) or re.search(r'\+\d_', c):
                    return ('canonical splice (incl. small del touching donor/acceptor)', '')
                return ('intragenic ' + kd + ', no whole exon', '')
            return (exon_label(kd, ex), exon_set_label(ex))
    # start loss
    if re.match(r'c\.[123](?:[ACGT]>|del|dup|ins|_|$)', c) or re.search(r'p\.Met1(?!\d)', prot) or re.search(r'p\.Met\?', prot):
        return ('start-loss / initiation codon', '')
    if 'ext' in prot:
        return ('stop-loss / C-terminal extension', '')
    if c.startswith('c.-'):
        return ("5' UTR", '')
    if c.startswith('c.*'):
        return ("3' UTR", '')
    if 'fs' in prot: return ('frameshift', '')
    if 'Ter' in prot or '*' in prot: return ('nonsense', '')
    if re.search(r'p\.[A-Za-z]{3}\d+(_[A-Za-z]{3}\d+)?(del|dup|ins|delins)', prot):
        return ('in-frame small del/dup/ins (protein-level)', '')
    if re.search(r'c\.\d+[+-]\d+', c) or re.search(r'c\.\d+_\d+[+-]\d+', c):
        if re.search(r'c\.\d+[+-][12](?!\d)', c) or re.search(r'c\.\d+\+[12]_', c) or re.search(r'c\.\d+_\d+\+[1-4]', c):
            return ('canonical splice', '')
        m2 = re.search(r'c\.\d+([+-])(\d+)', c)
        k = int(m2.group(2)) if m2 else 99
        sgn = m2.group(1) if m2 else '+'
        if (sgn == '+' and 3 <= k <= 6) or (sgn == '-' and k == 3):
            return ('splice-region intronic (+3..+6, -3)', '')
        if (sgn == '+' and k > 6) or (sgn == '-' and k > 3):
            return ('deeper intronic (beyond +6 / -3)', '')
        return ('intronic other', '')
    if prot.endswith('=') or re.search(r'\(p\.[A-Za-z]{3}\d+=\)', t):
        return ('synonymous', '')
    if re.search(r'p\.[A-Za-z]{3}\d+[A-Za-z]{3}$', prot):
        return ('missense', '')
    if re.search(r'(del|dup|ins|inv)', c):
        return ('coding small del/dup/ins/inv, no protein text', '')
    return ('unclassified', '')

NOT_OTH = ('missense', 'nonsense', 'frameshift', 'canonical splice', 'canonical splice (incl. small del touching donor/acceptor)')
def column(k):
    if k in ('missense',): return 'MWW/MSD'
    if k == 'nonsense': return 'NSN/NSE'
    if k == 'frameshift': return 'FS'
    if k.startswith('canonical splice'): return 'SPL'
    if k.startswith('whole-gene'): return 'DEL (large CNV)'
    if k.startswith('exon-level deletion') and ('out-of-frame' in k or 'start codon' in k): return 'DEL'
    if k.startswith('genomic, outside gene'): return 'not WWOX'
    return 'OTH-candidate'

cols = ['P/LP', 'VUS', 'CONFL', 'B/LB', 'other/none', 'ALL']
table = collections.defaultdict(collections.Counter)
exons_by = collections.defaultdict(collections.Counter)
listing = []
for r in rows:
    k, ex = classify(r)
    b = band(r['classification'])
    table[k][b] += 1; table[k]['ALL'] += 1
    if ex: exons_by[k][ex + ' | ' + b] += 1
    if want and k == want:
        listing.append((b, r['title'], ex))

print('records', len(rows))
print('%-82s' % 'type' + ''.join('%8s' % c for c in cols) + '  column')
for k in sorted(table, key=lambda z: (column(z), -table[z]['ALL'])):
    print('%-82s' % k + ''.join('%8d' % table[k][c] for c in cols) + '  ' + column(k))
tot = collections.Counter()
for k in table:
    for c in cols: tot[c] += table[k][c]
print('%-82s' % 'TOTAL' + ''.join('%8d' % tot[c] for c in cols))
agg = collections.Counter()
for k in table:
    agg[column(k)] += table[k]['P/LP']
print('\nP/LP records by matrix column (this window\'s rules):', dict(agg))
print('\nexon sets (type -> exon set | band : count):')
for k in exons_by:
    for ks, v in sorted(exons_by[k].items()):
        print('  ', k[:60], '|', ks, ':', v)
if '--plp-oth' in sys.argv:
    print('\nALL P/LP records in OTH-candidate or DEL columns (variant name only):')
    for r in rows:
        k, ex = classify(r)
        if band(r['classification']) == 'P/LP' and column(k) in ('OTH-candidate', 'DEL', 'DEL (large CNV)'):
            print(column(k), '|', k[:70], '|', ex, '|', r['title'][:75], '|', r['review_status'][:28])
if want:
    print('\n--list', want)
    for b, t, ex in sorted(listing):
        print(b, '|', t, '|', ex)
