#!/usr/bin/env python3
"""ADV-685: records that assert something is unavailable / not retrieved / not held while the programme holds it. REPORT AND ROUTE ONLY; no record is edited.
Claim unit = ONE LINE of a record that holds (a) a non-holding phrase and (b) an identifier (PMID, PMC id, GEO, ArrayExpress, MetaboLights, SRA/ENA accession, DOI).
Holdings = file NAMES under files/ (symlinked directories not followed); an id is 'named' when it appears in a path as a whole token (digit boundaries).
A claim is CONTRADICTION-CANDIDATE when the id is named by some file under files/; the class of the held file (full text, supplement, data, figure, other) is reported so a reader can tell
whether the held thing is the thing the claim denies. Multi-line claims, claims without an identifier, and holdings that carry the id only inside a file's content are NOT reached.
Usage: python3 -I ADV-685_census.py <worktree root> <primary root with files/> <out prefix>"""
import os, re, sys, json, collections
WT, PRIM, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
SCOPE = os.path.join(WT, 'disease-models/wwox')
SHAPES = {
 'not_retrieved': r'not (yet |been )?(retrieved|downloaded|acquired|obtained|fetched)|never (retrieved|obtained|downloaded)|retrieval (is )?(owed|pending|outstanding)|no local copy|not held|not on disk|not in the corpus|not (yet )?in (the )?(held|local)',
 'not_accessible': r'not (publicly )?(retrievable|accessible|available|openly available)|access.limited|inaccessible|behind a paywall|paywalled?|subscription[- ]only|cloudflare|challenge page|HTTP 40[13]|(?<![\d.])40[13] (forbidden|unauthori[sz]ed|missingkey|error)|(answered|returned?|returns|gave|got|is) (an? )?40[13](?![\d.])',
 'no_fulltext': r'no (open[- ]access )?full[- ]?text|full[- ]?text (is )?(not available|unavailable|not held|not retrieved|not accessible)|could not be (retrieved|obtained|accessed)',
}
SHAPE_RE = {k: re.compile(v, re.I) for k, v in SHAPES.items()}
ID_RE = [('PMID', re.compile(r'PMID[:\s#]*0*(\d{6,9})(?!\d)', re.I)), ('PMC', re.compile(r'\b(PMC\d{5,9})\b')),
         ('GEO', re.compile(r'\b(GS[EM]\d{4,8})\b')), ('AE', re.compile(r'\b(E-[A-Z]{3,5}-\d{2,8})\b')), ('MTBLS', re.compile(r'\b(MTBLS\d{1,6})\b')),
         ('SRA', re.compile(r'\b(PRJ[EN][AB]\d{4,9}|SR[PXR]\d{5,9}|ERP\d{5,9})\b')), ('DOI', re.compile(r'\b(10\.\d{4,9}/[^\s"\'<>)\],;|]+)'))]
# ---- holdings index (names only) ----
paths = []
for r, ds, fs in os.walk(os.path.join(PRIM, 'files')):
    ds[:] = [d for d in ds if not os.path.islink(os.path.join(r, d))]
    for f in fs: paths.append(os.path.relpath(os.path.join(r, f), PRIM))
tok = collections.defaultdict(set)
for i, p in enumerate(paths):
    for m in re.finditer(r'(?<!\d)(\d{6,9})(?!\d)', p): tok[m.group(1)].add(i)
    for m in re.finditer(r'(PMC\d{5,9}|GS[EM]\d{4,8}|E-[A-Z]{3,5}-\d{2,8}|MTBLS\d{1,6}|PRJ[EN][AB]\d{4,9}|SR[PXR]\d{5,9}|ERP\d{5,9})', p, re.I): tok[m.group(1).upper()].add(i)
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
npaths = [norm(p) for p in paths]
def held(kind, ident):
    if kind == 'DOI':
        key = norm(ident.rstrip('.'))
        if len(key) < 12: return []
        return [i for i, n in enumerate(npaths) if key in n]
    return sorted(tok.get(ident.upper() if kind != 'PMID' else ident, ()))
def klass(p):
    pl = p.lower(); ext = os.path.splitext(pl)[1]
    if '/figures/' in pl or ext in ('.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg'): return 'figure'
    if '/supplement' in pl: return 'supplement'
    if '/geo/' in pl or 'series_matrix' in pl or ext in ('.gz', '.tar', '.npz', '.mtx') : return 'data'
    if '/fulltext/' in pl and ext in ('.xml', '.pdf', '.txt', '.html', '.htm', '.md'): return 'fulltext'
    return 'other'
# ---- records ----
files = []
for r, ds, fs in os.walk(SCOPE):
    ds[:] = [d for d in ds if d not in ('.git', '__pycache__')]
    for f in fs:
        if os.path.splitext(f)[1].lower() in ('.md', '.json', '.tsv', '.txt'):
            files.append(os.path.join(r, f))
def denied(line, shape_start):
    w = line[max(0, shape_start - 160): shape_start + 160].lower()
    if re.search(r'supplement|table s\d|fig(ure)?s?\.? ?s\d|supp\. ', w): return 'supplement'
    if re.search(r'raw (data|reads|spectra)|fastq|bundle|matrix|dataset|deposit|accession|series|single-cell|e-mtab|mtbls|\bgse|assignment file|metabolite', w): return 'data'
    if re.search(r'figure|panel|image|\bfig\b', w): return 'figure'
    return 'fulltext'
claims = []; pop = collections.Counter()
for p in files:
    rel = os.path.relpath(p, WT)
    if '/ADV-685' in rel or rel.endswith('fulltext_read_receipts.jsonl'): continue
    try: lines = open(p, encoding='utf8', errors='ignore').read().split('\n')
    except Exception: continue
    pop['record_files_scanned'] += 1
    for n, line in enumerate(lines, 1):
        if len(line) > 6000: line = line[:6000]
        sh = [k for k, rx in SHAPE_RE.items() if rx.search(line)]
        if not sh: continue
        pop['lines_with_a_non_holding_phrase'] += 1
        ids = []
        for kind, rx in ID_RE:
            for m in rx.finditer(line): ids.append((kind, m.group(1)))
        if not ids: pop['phrase_lines_without_identifier'] += 1; continue
        pop['phrase_lines_with_identifier'] += 1
        ms = [rx.search(line) for k, rx in SHAPE_RE.items() if k in sh]; st = min(m.start() for m in ms if m)
        dc = denied(line, st)
        for kind, ident in set(ids): claims.append((rel, n, sh, kind, ident, dc, len(set(ids))))
res = []
cache = {}
for rel, n, sh, kind, ident, dc, nid in claims:
    if (kind, ident) not in cache: cache[(kind, ident)] = held(kind, ident)
    h = cache[(kind, ident)]
    hc = sorted({klass(paths[i]) for i in h}); res.append((rel, n, '+'.join(sh), kind, ident, len(h), '+'.join(hc), dc, nid, int(bool(h) and (dc in hc or (dc == 'data' and 'other' in hc and kind in ('GEO','AE','MTBLS','SRA'))))))
with open(OUT + '_claims.tsv', 'w') as o:
    o.write('record\tline\tshape\tid_kind\tid\tfiles_naming_id\theld_classes\tdenied_class\tids_on_line\tcandidate\n')
    for r in res: o.write('\t'.join(map(str, r)) + '\n')
tot = collections.Counter(); 
for r in res: tot['claim_id_pairs'] += 1; tot['named_by_files' if r[5] else 'not_named_by_files'] += 1
pop.update({'files_under_files_dir': len(paths), 'claim_id_pairs': len(res), 'distinct_ids': len({(r[3], r[4]) for r in res}), 'distinct_ids_named_by_a_file': len({(r[3], r[4]) for r in res if r[5]}), 'distinct_records_with_a_claim': len({r[0] for r in res})})
print(json.dumps(dict(pop), indent=1))
bykind = collections.Counter((r[3], bool(r[5])) for r in res); print('pairs by id kind and named?', dict(bykind))
