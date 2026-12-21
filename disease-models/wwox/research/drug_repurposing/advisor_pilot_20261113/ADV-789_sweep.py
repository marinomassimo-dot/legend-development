#!/usr/bin/env python3
"""ADV-789 (HE) sweep: held full texts -> documents carrying a Wwox-model ECoG/EEG/field-potential RECORDING.
Usage: python3 -I ADV-789_sweep.py <repo-root-with-files/> <out-prefix>
Reuses the ADV-668 text extraction and document key (PMID, then PMC, then DOI, then path). Read-only.
Rules fixed BEFORE the first run (written 2026-12-21):
  unit = distinct document key after md5 text de-duplication (never files).
  REC term  = electrocorticogra*, ECoG, EEG, electroencephalogra*, local field potential, LFP, field potential.
  WWOX term = WWOX, Wwox, WOX1.
  Stage 1: census of documents by REC term and by WWOX term and by both; both split by WWOX mention count (>=1, >=5, >=15).
  Stage 2 (candidate rule): a document is a CANDIDATE RECORDING document if it has >=5 WWOX mentions AND a 'recording sentence':
     a sentence containing a REC term AND one of {implant, electrode, recorded, recording, montage, telemetr, video-EEG, anesthet, anaesthet, freely moving}.
  Stage 3: candidates are READ by me; a RECORDING is counted only with a verbatim sentence naming species/model, preparation and genotype.
  Not blind to the ADV-232 answer (IT, 2026-11-25), which I read first; the sweep tests whether anything beyond ADV-232's six sources appears.
"""
import os, re, sys, json, subprocess, collections, html, hashlib, zipfile
ROOT, OUT = sys.argv[1], sys.argv[2]
DIRS = ['files/fulltext', 'files/supplement']
TEXT = {'.xml', '.txt', '.html', '.htm', '.md', '.tsv', '.csv', '.docx', '.xlsx'}
REC = re.compile(r'electrocorticogra|\bECoG\b|\bEEG\b|electroencephalogra|local field potential|\bLFP\b|field potential', re.I)
WW = re.compile(r'WWOX|Wwox|WOX1')
RECSENT = re.compile(r'implant|electrode|recorded|recording|montage|telemetr|video-?EEG|anesthet|anaesthet|freely.moving', re.I)
def to_text(p):
    ext = os.path.splitext(p)[1].lower()
    try:
        if ext == '.pdf':
            return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, timeout=120).stdout.decode('utf8', 'ignore')
        if ext in ('.docx', '.xlsx'):
            z = zipfile.ZipFile(p); parts = [n for n in z.namelist() if n.endswith('.xml') and ('word/document' in n or 'sharedStrings' in n or 'worksheets/sheet' in n)]
            return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', z.read(n).decode('utf8', 'ignore'))) for n in parts)
        if ext in TEXT:
            s = open(p, 'rb').read().decode('utf8', 'ignore')
            if ext in ('.xml', '.html', '.htm'): s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
            return s
    except Exception: return None
    return None
def key(rel):
    b = os.path.basename(rel); m = re.search(r'PMID(\d{6,9})', rel)
    if m: return 'PMID' + m.group(1)
    m = re.search(r'PMC(\d{5,9})', rel)
    if m: return 'PMC' + m.group(1)
    m = re.search(r'(DOI[0-9._A-Za-z-]+?)(?:_|\.pdf|\.html|\.xml|$)', b)
    return m.group(1) if m else os.path.dirname(rel) + '/' + b
files = collections.Counter(); seen = set(); docs = {}
for D in DIRS:
    for r, ds, fs in os.walk(os.path.join(ROOT, D)):
        for f in fs:
            p = os.path.join(r, f); rel = os.path.relpath(p, ROOT); ext = os.path.splitext(f)[1].lower()
            files['all_files'] += 1
            if ext not in TEXT and ext != '.pdf': continue
            t = to_text(p)
            if not t or len(t) < 200: files['no_text'] += 1; continue
            h = hashlib.md5(t.encode('utf8', 'ignore')).hexdigest()
            if h in seen: files['duplicate_text'] += 1; continue
            seen.add(h); files['text_files'] += 1
            k = key(rel); nr = len(REC.findall(t)); nw = len(WW.findall(t))
            d = docs.setdefault(k, {'files': [], 'rec': 0, 'ww': 0, 'sents': []})
            d['files'].append(rel); d['rec'] += nr; d['ww'] += nw
            if nw >= 5 and nr:
                for s in re.split(r'(?<=[.!?])\s+', re.sub(r'\s+', ' ', t)):
                    if REC.search(s) and RECSENT.search(s) and len(s) < 900: d['sents'].append(s)
n = lambda f: sum(1 for d in docs.values() if f(d))
den = {'files': dict(files), 'distinct_docs': len(docs),
 'rec_docs': n(lambda d: d['rec'] > 0), 'wwox_docs': n(lambda d: d['ww'] > 0),
 'both_ww>=1': n(lambda d: d['rec'] > 0 and d['ww'] >= 1), 'both_ww>=5': n(lambda d: d['rec'] > 0 and d['ww'] >= 5),
 'both_ww>=15': n(lambda d: d['rec'] > 0 and d['ww'] >= 15),
 'candidate_docs(ww>=5 + recording sentence)': n(lambda d: d['sents'])}
json.dump(den, open(OUT + '_denominators.json', 'w'), indent=1)
with open(OUT + '_candidates.tsv', 'w') as o:
    o.write('doc\twwox_mentions\trec_mentions\tn_recording_sentences\tfiles\n')
    for k, d in sorted(docs.items(), key=lambda x: -x[1]['ww']):
        if d['sents']: o.write(f"{k}\t{d['ww']}\t{d['rec']}\t{len(d['sents'])}\t{';'.join(d['files'][:2])}\n")
with open(OUT + '_ww5_rec.tsv', 'w') as o:
    o.write('doc\twwox_mentions\trec_mentions\tn_recording_sentences\tfirst_file\n')
    for k, d in sorted(docs.items(), key=lambda x: -x[1]['ww']):
        if d['ww'] >= 5 and d['rec']: o.write(f"{k}\t{d['ww']}\t{d['rec']}\t{len(d['sents'])}\t{d['files'][0]}\n")
json.dump({k: d['sents'][:12] for k, d in docs.items() if d['sents']}, open(OUT + '_sentences.json', 'w'))
print(json.dumps(den, indent=1))
