#!/usr/bin/env python3
"""ADV-679 second pass: for each mention-level candidate (ADV-679_sweep.py output), flag by a mechanical author-line test whether a held author line (first 8,000 characters of any file of the document) names a decisive-paper group member.
Not a judgement of independence or comparability: 'same-group token present' means the group's name is in the first 8,000 characters of a held file; 'not flagged' means only that it is not.
Usage: python3 -I ADV-679_classify.py <repo root> <sweep candidates tsv> <out tsv>"""
import os, re, sys, csv, subprocess, html, collections
ROOT, CAND, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
GROUP = {'C1': r'Aqeilan', 'C2': r'Aqeilan', 'C3': r'Lucas-Clarke|Hodge', 'C4': r'Hsu\b.*Chang|Chang.*\bHsu\b'}
def key(rel):
    m = re.search(r'PMID(\d{6,9})', rel)
    if m: return 'PMID' + m.group(1)
    m = re.search(r'PMC(\d{5,9})', rel)
    if m: return 'PMC' + m.group(1)
    b = os.path.basename(rel); m = re.search(r'(DOI[0-9._A-Za-z-]+?)(?:_|\.pdf|\.html|\.xml|$)', b)
    return m.group(1) if m else os.path.dirname(rel) + '/' + b
rows = list(csv.DictReader(open(CAND), delimiter='\t')); want = {r['doc'] for r in rows}
head = collections.defaultdict(str)
for D in ('files/fulltext', 'files/supplement'):
    for r, ds, fs in os.walk(os.path.join(ROOT, D)):
        for f in fs:
            p = os.path.join(r, f); rel = os.path.relpath(p, ROOT); k = key(rel)
            if k not in want and rel not in want: continue
            ext = os.path.splitext(f)[1].lower()
            try:
                if ext == '.pdf': t = subprocess.run(['pdftotext', '-l', '3', '-layout', p, '-'], capture_output=True, timeout=60).stdout.decode('utf8', 'ignore')
                elif ext in ('.xml', '.html', '.htm', '.txt', '.md'): t = open(p, 'rb').read(60000).decode('utf8', 'ignore'); t = html.unescape(re.sub(r'<[^>]+>', ' ', t)) if ext != '.txt' else t
                else: continue
            except Exception: continue
            head[k if k in want else rel] += ' ' + re.sub(r'\s+', ' ', t[:8000])
with open(OUT, 'w') as o:
    o.write('claim\tdoc\talias_of_decisive_paper\tsame_group_token_in_first_8000_chars\theld_head_text_found\n')
    c = collections.Counter()
    for r in rows:
        cl = r['claim'][:2]; h = head.get(r['doc'], ''); tok = bool(h and re.search(GROUP[cl], h, re.I | re.S))
        if r['alias_of_decisive_paper'] != '-': cat = 'alias'
        elif tok: cat = 'same-group token'
        elif not h: cat = 'no head text'
        else: cat = 'not flagged'
        c[(r['claim'][:3] if r['claim'][:3] == 'C1t' else cl, cat)] += 1
        o.write(f"{r['claim']}\t{r['doc']}\t{r['alias_of_decisive_paper']}\t{int(tok)}\t{int(bool(h))}\n")
for (cl, cat), n in sorted(c.items()): print(cl, cat, n)
