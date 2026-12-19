#!/usr/bin/env python3
"""ADV-670: count and classify, do not read. (1) documents that hold a peer-review or author-response file; (2) documents whose figures are only inside a PDF.
Identification is by file NAME, by a HEADER MARKER in the first ~3 pages / 6,000 characters, or by a JATS <sub-article> type; the review content is never read or printed.
Usage: python3 -I ADV-670_identify.py <repo-root-with-files/> <ADV-669_doc_sets.tsv> <outdir>"""
import os, re, sys, csv, json, html, zipfile, subprocess, collections
ROOT, SETS, OUT = sys.argv[1:4]
NAME = re.compile(r'peer[ _-]?review|review[ _-]?(process|file)|reviewer|rebuttal|response[ _-]?to[ _-]?(the[ _-]?)?(review|comment|referee)|decision[ _-]?letter|author[ _-]?response|point[ _-]?by[ _-]?point|referee', re.I)
MARK = re.compile(r'Reviewer\s*(#|No\.?\s*)?\s*[1-4]\b|Referee\s*#?\s*[1-4]\b|Peer Review File|Review Process File|Transparent Peer Review|Response to (the )?Reviewers?|Point[- ]by[- ]point|Decision letter|Author Response|Reviewers?[’\']? comments|Comments to the Authors?', re.I)
SUB = re.compile(r'<sub-article[^>]*article-type="([^"]+)"', re.I)
TIER1 = {'reviewer-report', 'referee-report', 'decision-letter', 'editor-report', 'aggregated-review-documents'}; TIER2 = {'author-comment', 'reply', 'author-reply'}
IMG = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.tif', '.tiff', '.eps', '.emf'}; TXT = {'.xml', '.html', '.htm', '.txt', '.docx'}
def key(rel):
    m = re.search(r'PMID(\d{6,9})', rel)
    if m: return 'PMID' + m.group(1)
    m = re.search(r'PMC(\d{5,9})', rel)
    return 'PMC' + m.group(1) if m else None
def head(p, n=6000):
    ext = os.path.splitext(p)[1].lower()
    try:
        if ext == '.pdf': return subprocess.run(['pdftotext', '-l', '3', '-layout', p, '-'], capture_output=True, timeout=60).stdout.decode('utf8', 'ignore')[:n]
        if ext in ('.txt', '.md'): return open(p, 'rb').read(n).decode('utf8', 'ignore')
        if ext in ('.xml', '.html', '.htm'): return html.unescape(re.sub(r'<[^>]+>', ' ', open(p, 'rb').read(20000).decode('utf8', 'ignore')))[:n]
        if ext == '.docx': return html.unescape(re.sub(r'<[^>]+>', ' ', zipfile.ZipFile(p).read('word/document.xml').decode('utf8', 'ignore')))[:n]
    except Exception: pass
    return ''
def fulltext_has_wwox(p):
    ext = os.path.splitext(p)[1].lower()
    try:
        if ext == '.pdf': t = subprocess.run(['pdftotext', p, '-'], capture_output=True, timeout=90).stdout.decode('utf8', 'ignore')
        else: t = open(p, 'rb').read().decode('utf8', 'ignore')
        return bool(re.search(r'WWOX|Wwox|WOX1', t))
    except Exception: return False
files = []
for D in ('files/fulltext', 'files/supplement'):
    for r, ds, fs in os.walk(os.path.join(ROOT, D)):
        for f in fs: files.append(os.path.join(r, f))
doc = collections.defaultdict(lambda: {'pdf': [], 'txt': [], 'img': 0}); pr = []
for p in files:
    rel = os.path.relpath(p, ROOT); ext = os.path.splitext(p)[1].lower(); k = key(rel)
    if k:
        if ext == '.pdf': doc[k]['pdf'].append(p)
        elif ext in TXT: doc[k]['txt'].append(p)
        elif ext in IMG: doc[k]['img'] += 1
    if ext in ('.pdf', '.txt', '.md', '.xml', '.html', '.htm', '.docx'):
        n = bool(NAME.search(rel)); t = head(p); c = bool(MARK.search(t)); types = set()
        if ext == '.xml': types = set(SUB.findall(open(p, 'rb').read().decode('utf8', 'ignore')))
        tier = 1 if (n or c or types & TIER1) else (2 if types & TIER2 else 0)
        if tier: pr.append({'doc': k or 'UNKEYED', 'file': rel, 'by_name': n, 'by_marker': c, 'jats': ';'.join(sorted(types & (TIER1 | TIER2))), 'tier': tier})
# WWOX relevance of each review-bearing document: any non-review text of the same key mentions WWOX
rev_files = {x['file'] for x in pr}
wwox = {}
for k in {x['doc'] for x in pr if x['doc'] != 'UNKEYED'}:
    cands = [p for p in doc[k]['txt'] + doc[k]['pdf'] if os.path.relpath(p, ROOT) not in rev_files or os.path.splitext(p)[1] == '.xml']
    wwox[k] = any(fulltext_has_wwox(p) for p in cands)
sets = {r['doc']: r for r in csv.DictReader(open(SETS), delimiter='\t')}
with open(os.path.join(OUT, 'ADV-670_review_files.tsv'), 'w') as o:
    o.write('doc\ttier\tby_name\tby_marker\tjats_types\twwox_in_doc\tsubstitution_mention\tnatural\tsix\tfile\n')
    for x in sorted(pr, key=lambda x: (x['doc'], x['file'])):
        s = sets.get(x['doc'], {})
        o.write(f"{x['doc']}\t{x['tier']}\t{int(x['by_name'])}\t{int(x['by_marker'])}\t{x['jats']}\t{int(wwox.get(x['doc'], False))}\t{s.get('mention', 0)}\t{s.get('natural', 0)}\t{s.get('six', 0)}\t{x['file']}\n")
# PDF-only documents and figures only inside a PDF
def emb(p):
    try:
        n = 0
        for l in subprocess.run(['pdfimages', '-list', p], capture_output=True, timeout=60).stdout.decode('utf8', 'ignore').splitlines()[2:]:
            c = l.split()
            if len(c) > 4 and c[2] == 'image' and int(c[3]) >= 200 and int(c[4]) >= 200: n += 1
        return n
    except Exception: return 0
rows = []
for k, d in doc.items():
    if not d['pdf']: continue
    e = sum(emb(p) for p in d['pdf']); onlypdf = not d['txt']
    rows.append((k, len(d['pdf']), int(onlypdf), d['img'], e, int(any(fulltext_has_wwox(p) for p in d['pdf'] + d['txt']))))
with open(os.path.join(OUT, 'ADV-670_pdf_docs.tsv'), 'w') as o:
    o.write('doc\tn_pdf\tonly_pdf_no_text_form\tstandalone_images\tembedded_images_ge200px\twwox_in_doc\n')
    for r in sorted(rows): o.write('\t'.join(map(str, r)) + '\n')
unk_pdf = sum(1 for p in files if p.lower().endswith('.pdf') and not key(os.path.relpath(p, ROOT)))
t1 = {x['doc'] for x in pr if x['tier'] == 1}; t2 = {x['doc'] for x in pr if x['tier'] == 2} - t1
print('files scanned', len(files), '| review-bearing files tier1', sum(x['tier'] == 1 for x in pr), 'tier2', sum(x['tier'] == 2 for x in pr))
print('documents tier1', len(t1), '(incl UNKEYED)' if 'UNKEYED' in t1 else '', '| tier2-only', len(t2))
print('tier1 documents mentioning WWOX', sum(1 for k in t1 if wwox.get(k)), '| with a substitution mention', sum(1 for k in t1 if sets.get(k, {}).get('mention') == '1'), '| natural', sum(1 for k in t1 if sets.get(k, {}).get('natural') == '1'), '| six', sum(1 for k in t1 if sets.get(k, {}).get('six') == '1'))
print('by rule (tier1 files): name', sum(x['by_name'] for x in pr if x['tier'] == 1), 'marker', sum(x['by_marker'] for x in pr if x['tier'] == 1), 'jats', sum(1 for x in pr if x['tier'] == 1 and x['jats']))
print('documents with a PDF', len(rows), '| unkeyed PDFs', unk_pdf)
print('  held only as PDF (no xml/html/txt/docx form):', sum(r[2] for r in rows), '| of which WWOX-mentioning', sum(r[2] and r[5] for r in rows))
print('  PDF documents with no standalone image and >=1 embedded image >=200 px:', sum(1 for r in rows if r[3] == 0 and r[4] > 0), '| WWOX-mentioning', sum(1 for r in rows if r[3] == 0 and r[4] > 0 and r[5]))
print('  same, held only as PDF:', sum(1 for r in rows if r[3] == 0 and r[4] > 0 and r[2]), '| WWOX-mentioning', sum(1 for r in rows if r[3] == 0 and r[4] > 0 and r[2] and r[5]))
print('  WWOX-mentioning PDF documents:', sum(r[5] for r in rows), '| of those with substitution mention', sum(1 for r in rows if r[5] and sets.get(r[0], {}).get('mention') == '1'), '| six', sum(1 for r in rows if sets.get(r[0], {}).get('six') == '1'))
