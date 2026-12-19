#!/usr/bin/env python3
"""ADV-672 (re-run of ADV-669 with files/figures added to the perimeter): cross the held image files with the documents that mention a WWOX substitution. COUNTS AND FILE NAMES ONLY:
no image is opened, captioned, OCR'd or described (file size is read from the directory entry).
Usage: python3 -I ADV-669_cross.py <repo-root-with-files/> <ADV-668 sweep out .tsv (scratch, not committed)> <out doc_sets .tsv>"""
import csv, os, re, sys, collections
ROOT, SWEEP, OUT = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__)); WT = os.path.normpath(os.path.join(HERE, '../../..'))
A3 = {'Ala':'A','Arg':'R','Asn':'N','Asp':'D','Cys':'C','Gln':'Q','Glu':'E','Gly':'G','His':'H','Ile':'I','Leu':'L','Lys':'K','Met':'M','Phe':'F','Pro':'P','Ser':'S','Thr':'T','Trp':'W','Tyr':'Y','Val':'V'}
natural = set(); rx = re.compile(r'p\.([A-Za-z]{3})(\d+)([A-Za-z]{3})\b')
def add(s):
    for m in rx.finditer(s):
        if m.group(1) in A3 and m.group(3) in A3: natural.add(f'{A3[m.group(1)]}{m.group(2)}{A3[m.group(3)]}')
for r in csv.DictReader(open(os.path.join(WT, 'analysis/data/WWOX_pathogenic_missense_classified.csv'))): add(r['protein'])
for r in csv.DictReader(open(os.path.join(HERE, 'ADV-659_setB_families.tsv')), delimiter='\t'): add(r['allele_1'] + ' ' + r['allele_2'])
six = {'P47T', 'A141T', 'P282A', 'G372R', 'Q230P', 'P252A'}; natural |= six | {'P47R', 'L239R', 'E17K'}
panel = re.compile(r'^[ST]\d{1,2}[A-K]$'); skip = {'T47D', 'T98G', 'A293T', 'M5S', 'M5T', 'S1P', 'T2D', 'T1D', 'A1R'}
flag = collections.defaultdict(lambda: {'mention': 0, 'windowed': 0, 'six': 0, 'natural': 0, 'natural_windowed': 0})
for r in csv.DictReader(open(SWEEP), delimiter='\t'):
    v = r['variant']
    if panel.match(v) or v in skip: continue
    f = flag[r['doc']]; f['mention'] = 1
    if r['measurement_terms']: f['windowed'] = 1
    if v in six: f['six'] = 1
    if v in natural: f['natural'] = 1
    if v in natural and r['measurement_terms']: f['natural_windowed'] = 1
IMG = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.tif', '.tiff', '.eps', '.emf'}
def key(rel):
    m = re.search(r'PMID(\d{6,9})', rel)
    if m: return 'PMID' + m.group(1)
    m = re.search(r'PMC(\d{5,9})', rel)
    if m: return 'PMC' + m.group(1)
    return 'UNATTRIBUTED'
img = collections.defaultdict(list)
for D in ('files/fulltext', 'files/supplement', 'files/figures'):
    for r, ds, fs in os.walk(os.path.join(ROOT, D)):
        for f in fs:
            if os.path.splitext(f)[1].lower() in IMG:
                p = os.path.join(r, f); img[key(os.path.relpath(p, ROOT))].append(os.path.getsize(p))
tot = sum(len(v) for v in img.values()); print('image files', tot, '| unattributed', len(img['UNATTRIBUTED']), '| attributed documents', len(img) - ('UNATTRIBUTED' in img))
for name in ('mention', 'windowed', 'six', 'natural', 'natural_windowed'):
    S = [d for d, f in flag.items() if f[name]]
    n = sum(len(img.get(d, [])) for d in S); big = sum(1 for d in S for s in img.get(d, []) if s >= 30000)
    print(f'{name}: {len(S)} docs; {sum(1 for d in S if d in img)} with images; {n} image files ({big} of >=30 KB)')
print('image files in documents with no substitution mention:', tot - sum(len(img.get(d, [])) for d in flag))
with open(OUT, 'w') as o:
    o.write('doc\tmention\twindowed\tsix\tnatural\tnatural_windowed\tn_image_files\tn_image_files_ge30KB\n')
    for d, f in sorted(flag.items()):
        o.write(f"{d}\t{f['mention']}\t{f['windowed']}\t{f['six']}\t{f['natural']}\t{f['natural_windowed']}\t{len(img.get(d, []))}\t{sum(1 for s in img.get(d, []) if s >= 30000)}\n")
