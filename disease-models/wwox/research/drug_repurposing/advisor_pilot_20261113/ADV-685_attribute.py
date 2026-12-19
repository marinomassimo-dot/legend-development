#!/usr/bin/env python3
"""ADV-685 second pass: attribute each non-holding phrase to the NEAREST identifier on its line (within 200 characters), drop phrases that report a dated access ATTEMPT (answered/returned 403 on a date), and test the held class precisely:
 fulltext = a main-text file (xml/pdf/txt/html) named by the id under files/fulltext; supplement = a file under a supplement folder; data = a data file (not a metadata json) named by the accession.
Output: ADV-685_candidates.tsv (one row per record, line, id, denied class) plus counts.  Usage: python3 -I ADV-685_attribute.py <worktree root> <primary root> <claims.tsv from ADV-685_census.py> <out prefix>"""
import os, re, sys, csv, json, collections
WT, PR, CLAIMS, OUT = sys.argv[1:5]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ADV-685_census.py')).read().split('# ---- holdings index (names only) ----')[0].split('WT, PRIM, OUT = sys.argv[1], sys.argv[2], sys.argv[3]')[1].replace("SCOPE = os.path.join(WT, 'disease-models/wwox')", ''))
paths = []
for r, ds, fs in os.walk(os.path.join(PR, 'files')):
    ds[:] = [d for d in ds if not os.path.islink(os.path.join(r, d))]
    for f in fs: paths.append(os.path.relpath(os.path.join(r, f), PR))
def named(kind, ident, p):
    if kind == 'DOI': return re.sub(r'[^a-z0-9]', '', ident.lower().rstrip('.')) in re.sub(r'[^a-z0-9]', '', p.lower())
    if kind == 'PMID': return re.search(r'(?<!\d)' + ident + r'(?!\d)', p) is not None
    return ident.lower() in p.lower()
def hclass(p):
    pl = p.lower(); ext = os.path.splitext(pl)[1]; b = os.path.basename(pl)
    if ext in ('.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg', '.tif', '.tiff'): return 'figure'
    if '/supplement' in pl or 'supp' in b or 'moesm' in b or b.startswith('mmc'): return 'supplement'
    if ext in ('.tsv', '.csv', '.gz', '.tar', '.npz', '.mtx', '.xlsx', '.zip') or ('maf' in b and ext == '.txt'): return 'data'
    if '/fulltext/' in pl and ext in ('.xml', '.pdf', '.txt', '.html', '.htm'): return 'fulltext'
    return 'other'
def denied(line, st):
    w = line[max(0, st - 160): st + 160].lower()
    if re.search(r'supplement|table s\d|fig(ure)?s?\.? ?s\d|supp\. ', w): return 'supplement'
    if re.search(r'raw (data|reads|spectra)|fastq|bundle|matrix|dataset|deposit|accession|series|single-cell|e-mtab|mtbls|\bgse|assignment file|metabolite', w): return 'data'
    if re.search(r'figure|panel|image|\bfig\b', w): return 'figure'
    return 'fulltext'
ATTEMPT = re.compile(r'(answered|returned?|returns|gave|got|is|was|received|served|replied)\W+(an? )?(http )?40[13]|http 40[13]|cloudflare|challenge page|40[13] (forbidden|unauthori[sz]ed|missingkey|error|study not accessible)|study not accessible', re.I)
rows = list(csv.DictReader(open(CLAIMS), delimiter='\t')); lines = {}
out = []; pop = collections.Counter(); seen = set()
for rec in sorted({r['record'] for r in rows}):
    try: L = open(os.path.join(WT, rec), encoding='utf8', errors='ignore').read().split('\n')
    except Exception: continue
    for n in sorted({int(r['line']) for r in rows if r['record'] == rec}):
        line = L[n - 1][:6000]
        ids = []
        for kind, rx in ID_RE:
            for m in rx.finditer(line): ids.append((m.start(), kind, m.group(1)))
        for k, rx in SHAPE_RE.items():
            for m in rx.finditer(line):
                near = [(abs(p - m.start()), p, kind, ident) for p, kind, ident in ids if abs(p - m.start()) <= 200]
                if not near: pop['phrase_with_no_identifier_within_200_chars'] += 1; continue
                d, p, kind, ident = min(near)
                pop['attributed_phrases'] += 1
                dc = denied(line, m.start())
                att = bool(ATTEMPT.search(line[max(0, m.start() - 60): m.end() + 60])) and k == 'not_accessible'
                if att: pop['dated_access_attempt_statements_excluded'] += 1; continue
                key = (rec, n, kind, ident, dc)
                if key in seen: continue
                seen.add(key)
                hf = [p2 for p2 in paths if named(kind, ident, p2)]
                hc = collections.Counter(hclass(p2) for p2 in hf)
                cand = int(dc in hc)
                out.append((rec, n, k, kind, ident, dc, len(hf), '+'.join(sorted(hc)), cand))
pop['distinct_record_line_id_class'] = len(out); pop['with_a_held_file_of_the_denied_class'] = sum(r[8] for r in out)
with open(OUT + '_attributed.tsv', 'w') as o:
    o.write('record\tline\tshape\tid_kind\tid\tdenied_class\tfiles_naming_id\theld_classes\tcandidate\n')
    for r in out: o.write('\t'.join(map(str, r)) + '\n')
print(json.dumps(dict(pop), indent=1))
