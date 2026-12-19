#!/usr/bin/env python3
"""ADV-680: what does held material say that links WWOX loss to acetylated polyamines / their enzymes, or links a metabolic state to the response to a sodium-channel antiseizure drug?
SWEEP AND REPORT ONLY: no candidate is judged; held material only; nothing opened by eye. Two perimeters, reported separately:
  A  files/fulltext + files/supplement (text, XML/HTML and PDF via pdftotext), unique text only (ADV-668/679 perimeter)
  B  tracked text files (.md .txt .tsv .py) under disease-models/wwox, excluding the registries/ folder (the two large registries are read by tool, not by grep) and the continuous_compounds/spermidine folder (reported separately by hand)
Term classes: ACET = acetylated polyamines and the enzymes that make/clear them; POLY = polyamine words; WWOX; DRUG = carbamazepine, oxcarbazepine, lamotrigine, phenytoin.
 W1 doc has WWOX and ACET anywhere; W2 an ACET term within 1500 chars of a WWOX mention; W3 a POLY term within 1500 chars of a WWOX mention;
 D2 a DRUG term within 1500 chars of a POLY or ACET term (a possible link of a metabolic state to the drug response; NOT tested for direction or comparability).
Usage: python3 -I ADV-680_sweep.py <repo root> <worktree root> <out prefix>"""
import os, re, sys, json, subprocess, collections, html, hashlib
ROOT, WT, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
TEXT = {'.xml', '.txt', '.html', '.htm', '.md', '.tsv', '.csv'}
WWOX = re.compile(r'WWOX|Wwox|WOX1|WOREE|SCAR12', re.I)
ACET = re.compile(r'acetylspermidine|acetyl-spermidine|N1-acetyl|N\(1\)-acetyl|N1-Ac|acetylspermine|acetylated polyamine|acetylpolyamine|\bSSAT\b|\bSAT1\b|\bSat1\b|\bSAT-1\b|spermidine/spermine N1|\bPAOX\b|\bPaox\b|polyamine oxidase|\bAPAO\b', re.I | re.S)
ACET = re.compile(ACET.pattern.replace('\\bSSAT\\b|\\bSAT1\\b|\\bSat1\\b|\\bSAT-1\\b|', '').replace('|\\bPAOX\\b|\\bPaox\\b', ''), re.I)   # case-insensitive part
ACET_CS = re.compile(r'\bSSAT\b|\bSAT1\b|\bSat1\b|\bSAT-1\b|\bPAOX\b|\bPaox\b|\bSMOX\b|\bSmox\b')                                              # gene symbols, case-sensitive
POLY = re.compile(r'polyamine|spermidine|spermine|putrescine|ornithine decarboxylase|\bODC1\b|spermine synthase', re.I)
DRUG = re.compile(r'carbamazepine|oxcarbazepine|lamotrigine|phenytoin|\bCBZ\b|\bOXC\b|\bLTG\b', re.I)
def to_text(p):
    ext = os.path.splitext(p)[1].lower()
    try:
        if ext == '.pdf': return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, timeout=120).stdout.decode('utf8', 'ignore')
        if ext in TEXT or ext in ('.py',):
            s = open(p, 'rb').read().decode('utf8', 'ignore')
            return html.unescape(re.sub(r'<[^>]+>', ' ', s)) if ext in ('.xml', '.html', '.htm') else s
    except Exception: return None
def key(rel):
    m = re.search(r'PMID(\d{6,9})', rel)
    if m: return 'PMID' + m.group(1)
    m = re.search(r'PMC(\d{5,9})', rel)
    if m: return 'PMC' + m.group(1)
    b = os.path.basename(rel); m = re.search(r'(DOI[0-9._A-Za-z-]+?)(?:_|\.pdf|\.html|\.xml|$)', b)
    return m.group(1) if m else os.path.dirname(rel) + '/' + b
def near(a, b, d=1500):
    j = 0; b = sorted(b)
    for x in a:
        for y in b:
            if abs(x - y) < d: return True
    return False
def scan(t):
    w = [m.start() for m in WWOX.finditer(t)]
    ac = [m.start() for m in ACET.finditer(t)] + [m.start() for m in ACET_CS.finditer(t)]
    po = [m.start() for m in POLY.finditer(t)]; dr = [m.start() for m in DRUG.finditer(t)]
    r = {'wwox': bool(w), 'acet': bool(ac), 'poly': bool(po), 'W1': bool(w and ac), 'W2': bool(w and ac and near(ac, w)), 'W3': bool(w and po and near(po, w)), 'D2': bool(dr and (po or ac) and near(dr, po + ac)), 'win': ''}
    if r['W2']: i = next(a for a in ac if any(abs(a - x) < 1500 for x in w)); r['win'] = re.sub(r'\s+', ' ', t[max(0, i - 200): i + 300])
    return r
res = {}
def run(perim, files):
    c = collections.Counter(); seen = set(); docs = set(); out = {}
    for p, rel in files:
        c['files_listed'] += 1; t = to_text(p)
        if not t or len(t) < 200: c['no_text_or_unsearchable_type'] += 1; continue
        h = hashlib.md5(t.encode('utf8', 'ignore')).hexdigest()
        if h in seen: c['duplicate_text'] += 1; continue
        seen.add(h); c['unique_text_files'] += 1; k = key(rel) if perim == 'A' else rel; docs.add(k); r = scan(t)
        for f in ('wwox', 'acet', 'poly'): c['files_' + f] += r[f]
        for f in ('W1', 'W2', 'W3', 'D2'):
            if r[f]: out.setdefault(f, {}).setdefault(k, r['win'] if f == 'W2' else '')
    c['distinct_docs'] = len(docs); res[perim] = (dict(c), out)
A = []
for D in ('files/fulltext', 'files/supplement'):
    for r, ds, fs in os.walk(os.path.join(ROOT, D)):
        for f in fs: A.append((os.path.join(r, f), os.path.relpath(os.path.join(r, f), ROOT)))
run('A', A)
ls = subprocess.run(['git', '-C', WT, 'ls-files', 'disease-models/wwox'], capture_output=True, text=True).stdout.split('\n')
B = [(os.path.join(WT, f), f) for f in ls if f.endswith(('.md', '.txt', '.tsv', '.py')) and '/registries/' not in f and 'continuous_compounds/spermidine/' not in f and '/ADV-680' not in f]
run('B', B)
with open(OUT + '_docs.tsv', 'w') as o, open(OUT + '_windows.tsv', 'w') as ow:
    o.write('perimeter\tlevel\tdoc\n'); ow.write('perimeter\tdoc\twindow\n')
    for p, (c, out) in res.items():
        for lv in ('W1', 'W2', 'W3', 'D2'):
            for k, w in sorted(out.get(lv, {}).items()):
                o.write(f'{p}\t{lv}\t{k}\n')
                if lv == 'W2': ow.write(f'{p}\t{k}\t{w}\n')
print(json.dumps({p: {'counts': c, 'levels': {lv: len(out.get(lv, {})) for lv in ('W1', 'W2', 'W3', 'D2')}} for p, (c, out) in res.items()}, indent=1))
