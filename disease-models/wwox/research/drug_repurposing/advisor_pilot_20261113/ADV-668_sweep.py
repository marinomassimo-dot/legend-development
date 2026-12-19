#!/usr/bin/env python3
"""ADV-668 sweep (pass 2: mention census, also docx/xlsx; the measurement-term flag is recorded, not required). Usage: python3 -I ADV-668_sweep.py <repo-root-with-files/> <out-prefix>.  Writes <out>.json and <out>.tsv; the TSV carries text windows from third-party papers and must NOT be committed.
ADV-668 sweep: held full texts (files/fulltext, files/supplement) -> WWOX missense substitutions with a protein-level measurement term nearby.
Read-only; stdlib + pdftotext. Output: TSV of hits + denominators JSON."""
import os, re, sys, json, subprocess, collections, html, hashlib
ROOT = sys.argv[1]; OUT = sys.argv[2]
DIRS = ['files/fulltext', 'files/supplement']
TEXT = {'.xml', '.txt', '.html', '.htm', '.md', '.tsv', '.csv', '.docx', '.xlsx'}
import zipfile
A3 = {'Ala':'A','Arg':'R','Asn':'N','Asp':'D','Cys':'C','Gln':'Q','Glu':'E','Gly':'G','His':'H','Ile':'I','Leu':'L','Lys':'K','Met':'M','Phe':'F','Pro':'P','Ser':'S','Thr':'T','Trp':'W','Tyr':'Y','Val':'V'}
A1 = ''.join(A3.values())
re3 = re.compile(r'\b(?:p\.\s?\(?)?(%s)(\d{1,3})(%s)\b' % ('|'.join(A3), '|'.join(A3)))
re1 = re.compile(r'(?<![A-Za-z0-9])(?:p\.\s?\(?)?([%s])(\d{1,3})([%s])(?![A-Za-z0-9])' % (A1, A1))
rewwox = re.compile(r'WWOX|Wwox|WOX1|WOX-1', re.I)
MEAS = re.compile(r'western|immunoblot|blot|half-life|half life|cycloheximide|\bCHX\b|pulse.?chase|degradation|turnover|protein (level|abundance|expression|stability)|expression level|abundance|lysate|immunofluorescence|immunostain|immunocyto|immunohisto|localis|localiz|subcellular|nuclear|stability|stable|unstable|solubilit|aggregat|proteasom|MG132|thermal|melting|enzymatic activity|activity assay|dehydrogenase activity|reductase activity|binding assay|co-?immunoprecip|pull-?down|absent protein|protein was (not|absent)|undetect|reduced (protein|level)', re.I)
def to_text(p):
    ext = os.path.splitext(p)[1].lower()
    try:
        if ext == '.pdf':
            r = subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, timeout=120); return r.stdout.decode('utf8', 'ignore')
        if ext in ('.docx', '.xlsx'):
            z = zipfile.ZipFile(p); parts = [n for n in z.namelist() if n.endswith('.xml') and ('word/document' in n or 'sharedStrings' in n or 'worksheets/sheet' in n)]
            return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', z.read(n).decode('utf8', 'ignore'))) for n in parts)
        if ext in TEXT:
            s = open(p, 'rb').read().decode('utf8', 'ignore')
            if ext in ('.xml', '.html', '.htm'): s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
            return s
    except Exception as e: return None
    return None
def key(rel):
    b = os.path.basename(rel); m = re.search(r'PMID(\d{6,9})', rel)
    if m: return 'PMID' + m.group(1)
    m = re.search(r'PMC(\d{5,9})', rel)
    if m: return 'PMC' + m.group(1)
    m = re.search(r'(DOI[0-9._A-Za-z-]+?)(?:_|\.pdf|\.html|\.xml|$)', b)
    return m.group(1) if m else os.path.dirname(rel) + '/' + b
files = collections.Counter(); den = collections.Counter(); hits = []; seen_hash = set(); docs = collections.defaultdict(set)
for D in DIRS:
    for r, ds, fs in os.walk(os.path.join(ROOT, D)):
        for f in fs:
            p = os.path.join(r, f); rel = os.path.relpath(p, ROOT); ext = os.path.splitext(f)[1].lower()
            files['all_files'] += 1; files['ext' + ext] += 1
            if ext not in TEXT and ext != '.pdf': continue
            t = to_text(p)
            if not t or len(t) < 200: files['no_text'] += 1; continue
            h = hashlib.md5(t.encode('utf8', 'ignore')).hexdigest()
            if h in seen_hash: files['duplicate_text'] += 1; continue
            seen_hash.add(h); den['text_files_examined'] += 1; docs['text'].add(key(rel))
            if not rewwox.search(t): continue
            den['mention_wwox'] += 1; docs['wwox'].add(key(rel))
            wpos = [m.start() for m in rewwox.finditer(t)]
            got = False
            for rx, three in ((re3, True), (re1, False)):
                for m in rx.finditer(t):
                    a, n, b = m.group(1), int(m.group(2)), m.group(3)
                    if three: a, b = A3[a], A3[b]
                    if not (1 <= n <= 414) or a == b: continue
                    s = m.start()
                    # gene context within 1500 chars
                    if not any(abs(s - w) < 1500 for w in wpos): continue
                    win = t[max(0, s - 350): s + 350]
                    ms = MEAS.findall(win)
                    got = True if ms else got
                    hits.append((rel, key(rel), f'{a}{n}{b}', ('3L' if three else '1L'), ','.join(sorted({x if isinstance(x, str) else x[0] for x in [mm.group(0).lower() for mm in MEAS.finditer(win)]}))[:80], re.sub(r'\s+', ' ', win)[:600]))
            if got: den['wwox_with_missense_and_measurement_term'] += 1; docs['hit'].add(key(rel))
json.dump({'files': files, 'denominators': den, 'distinct_docs_text': len(docs['text']), 'distinct_docs_wwox': len(docs['wwox']), 'distinct_docs_hit': len(docs['hit']), 'hits': len(hits)}, open(OUT + '.json', 'w'), indent=1, default=int)
with open(OUT + '.tsv', 'w') as o:
    o.write('file\tdoc\tvariant\tform\tmeasurement_terms\twindow\n')
    for h in hits: o.write('\t'.join(h) + '\n')
print(json.dumps({'den': den, 'docs': [len(docs[k]) for k in ('text', 'wwox', 'hit')], 'hits': len(hits)}, default=int))
