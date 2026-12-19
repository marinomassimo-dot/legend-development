#!/usr/bin/env python3
"""ADV-689: what does the HELD clinical record say about sodium-channel antiseizure medicines in the WWOX-DEE genotype class?  AGGREGATE COUNTS ONLY in the repository; mention windows stay in scratch.
Perimeter (as ADV-668/679): files/fulltext and files/supplement, text files and PDFs (pdftotext), unique text only.
A document is a CANDIDATE CLINICAL SOURCE when it mentions WWOX/WOREE/SCAR12 and carries clinical-report features; two definitions are reported side by side because the denominator depends on it:
  K_strict = WWOX-term >= 5 and patient-term >= 10 and genotype notation (c./p.) >= 3 and seizure term >= 5
  K_loose  = WWOX-term >= 1 and patient-term >= 3 and seizure term >= 1
Drug groups: CORE (carbamazepine, oxcarbazepine, lamotrigine), OTHER_NA (phenytoin, fosphenytoin, lacosamide, rufinamide, eslicarbazepine, cenobamate, mexiletine, lidocaine, relutrigine), MIXED (zonisamide, topiramate, valproate), CLASS (the phrase sodium channel blocker/inhibitor/antagonist, 'sodium-channel').
Usage: python3 -I ADV-689_sweep.py <primary root with files/> <out prefix (scratch)>"""
import os, re, sys, json, subprocess, collections, html, hashlib
ROOT, OUT = sys.argv[1], sys.argv[2]
DIRS = ['files/fulltext', 'files/supplement']; TEXT = {'.xml', '.txt', '.html', '.htm', '.md', '.tsv', '.csv'}
W = re.compile(r'WWOX|Wwox|WOX1|WOX-1|\bWOREE\b|\bSCAR12\b', re.I)
PAT = re.compile(r'\b(patient|proband|individual|child|children|case|sibling|infant|subject)s?\b', re.I)
GENO = re.compile(r'\bc\.\s?[\d*-]+[\dACGT_+\-]*\s?(?:[ACGT]>[ACGT]|del|dup|ins|delins)?|\bp\.\(?[A-Z][a-z]{2}\d+', 0)
SZ = re.compile(r'seizure|epilep|spasm|convuls|encephalopath', re.I)
G = {
 'CORE': re.compile(r'carbamazepin|oxcarbazepin|lamotrigin|\bCBZ\b|\bOXC\b|\bLTG\b|tegretol|trileptal|lamictal', re.I),
 'OTHER_NA': re.compile(r'phenytoin|lacosamide|rufinamide|eslicarbazepin|cenobamate|mexiletine|lidocaine|relutrigine|\bPHT\b|\bLCM\b', re.I),
 'MIXED': re.compile(r'zonisamide|topiramate|valpro|\bVPA\b|\bTPM\b', re.I),
 'CLASS': re.compile(r'sodium[- ]channel (block|inhibit|antagon|modulat)|Na\+?[- ]channel (block|inhibit)|Nav\d\.\d (block|inhibit)|sodium channel\w* (drug|medic)', re.I),
}
def to_text(p):
    ext = os.path.splitext(p)[1].lower()
    try:
        if ext == '.pdf': return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, timeout=120).stdout.decode('utf8', 'ignore')
        if ext in TEXT:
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
files = collections.Counter(); seen = set(); rows = []; wins = []
for D in DIRS:
    for r, ds, fs in os.walk(os.path.join(ROOT, D)):
        ds[:] = [d for d in ds if not os.path.islink(os.path.join(r, d))]
        for f in fs:
            p = os.path.join(r, f); rel = os.path.relpath(p, ROOT); ext = os.path.splitext(f)[1].lower(); files['all_files'] += 1
            if ext not in TEXT and ext != '.pdf': files['not_searchable_type'] += 1; continue
            t = to_text(p)
            if not t or len(t) < 200: files['no_text'] += 1; continue
            h = hashlib.md5(t.encode('utf8', 'ignore')).hexdigest()
            if h in seen: files['duplicate_text'] += 1; continue
            seen.add(h); files['text_files_examined'] += 1
            nW = len(W.findall(t))
            if not nW: continue
            files['text_files_mentioning_wwox'] += 1
            nP, nG, nS = len(PAT.findall(t)), len(GENO.findall(t)), len(SZ.findall(t))
            kS = nW >= 5 and nP >= 10 and nG >= 3 and nS >= 5; kL = nW >= 1 and nP >= 3 and nS >= 1
            c = {g: len(rx.findall(t)) for g, rx in G.items()}
            rows.append((key(rel), rel, nW, nP, nG, nS, int(kS), int(kL), c['CORE'], c['OTHER_NA'], c['MIXED'], c['CLASS']))
            if kL and (c['CORE'] or c['OTHER_NA'] or c['CLASS']):
                for g in ('CORE', 'OTHER_NA', 'CLASS'):
                    for m in G[g].finditer(t):
                        wins.append((key(rel), g, re.sub(r'\s+', ' ', t[max(0, m.start() - 300): m.end() + 300])))
with open(OUT + '_docs.tsv', 'w') as o:
    o.write('doc\tpath\tn_wwox\tn_patient_terms\tn_genotype_notation\tn_seizure_terms\tK_strict\tK_loose\tCORE\tOTHER_NA\tMIXED\tCLASS\n')
    for r in rows: o.write('\t'.join(map(str, r)) + '\n')
with open(OUT + '_windows.tsv', 'w') as o:
    o.write('doc\tgroup\twindow\n')
    for w in wins: o.write('\t'.join(w) + '\n')
print(json.dumps({'files': dict(files), 'docs_mentioning_wwox': len(rows), 'windows': len(wins)}))
