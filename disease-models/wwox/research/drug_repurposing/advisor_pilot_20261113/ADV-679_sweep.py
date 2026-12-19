#!/usr/bin/env python3
"""ADV-679: does held material OUTSIDE the cards contain a candidate independent report bearing on the decisive claims of the four decisive papers?
SWEEP AND REPORT ONLY: no candidate is judged; no figure is opened; no external search. Perimeter = ADV-668's: files/fulltext and files/supplement, text files and PDFs (pdftotext), unique text only.
For each claim three term classes are derived from the claim itself (not from the cards):  I = intervention, S = system, R = readout.
  L1 = document mentions WWOX and an I term           L2 = an I term within 1500 chars of a WWOX mention
  L3 = L2 + an S term and an R term within 1500 chars of that I mention (a MENTION-level candidate; comparability is not judged)
A candidate is excluded only if it is the decisive paper itself (by PMID in the path); same-group status is reported separately from held author lists where a JATS is held.
Usage: python3 -I ADV-679_sweep.py <repo root> <out prefix (scratch)>"""
import os, re, sys, json, subprocess, collections, html, hashlib
ROOT, OUT = sys.argv[1], sys.argv[2]
DIRS = ['files/fulltext', 'files/supplement']; TEXT = {'.xml', '.txt', '.html', '.htm', '.md', '.tsv', '.csv'}
W = re.compile(r'WWOX|Wwox|WOX1|WOX-1|\bWOREE\b|\bSCAR12\b', re.I)
CLAIMS = {
 'C1_AAV9_gene_replacement_Wwox_KO_mouse (PMID 42422765)': dict(self='42422765',
   I=re.compile(r'\bAAV\d*\b|adeno-associated|gene therapy|gene replacement|gene (re)?introduction|vector', re.I),
   S=re.compile(r'knock-?out|\bnull\b|-/-|deficien|\bmouse\b|\bmice\b|\blde\b|\bKO\b', re.I),
   R=re.compile(r'survival|spike.?wave|seizure|ECoG|\bEEG\b|body weight|glucose|glycaemi|rotarod|motor|gliosis|GFAP', re.I)),
 'C1t_AAV_only_Wwox_KO_mouse_seizure_survival (PMID 42422765, tightened after C1 broke on the term "vector")': dict(self='42422765',
   I=re.compile(r'\bAAV\d*\b|adeno-associated', re.I),
   S=re.compile(r'knock-?out|\bnull\b|-/-|deficien|\bmouse\b|\bmice\b|\blde\b|\bKO\b', re.I),
   R=re.compile(r'spike.?wave|seizure|ECoG|\bEEG\b|survival|epilep', re.I)),
 'C2_A51_or_MYC_inhibition_WWOX_deficient_organoid (PMID 42397075)': dict(self='42397075',
   I=re.compile(r'\bA51\b|BTX-?A51|MYC inhibit|\bMYCi|omomyc|10058-F4|CDK9 inhibit|CK1.{0,3} inhibit', re.I),
   S=re.compile(r'organoid|iPSC|hESC|neural progenitor|radial glia|cortical', re.I),
   R=re.compile(r'SOX2|progenitor|neurogenesis|NeuN|SATB2|CTIP2|MYC\+', re.I)),
 'C3_Ldh_knockdown_Wwox_reduced_fly_amyloid (PMID 42909904)': dict(self='42909904',
   I=re.compile(r'\bLdh\b|\bLDHA\b|lactate dehydrogenase|stiripentol|oxamate|GNE-?140|galloflavin', re.I),
   S=re.compile(r'Drosophila|\bfly\b|\bflies\b|amyloid|Abeta|A[ßβ]42|Alzheimer', re.I),
   R=re.compile(r'climbing|lifespan|lactate|rescue|neurodegenerat', re.I)),
 'C4_lithium_Wwox_null_provoked_seizure (PMID 32000863)': dict(self='32000863',
   I=re.compile(r'lithium|\bLiCl\b', re.I),
   S=re.compile(r'knock-?out|\bnull\b|-/-|deficien|\bmouse\b|\bmice\b|\blde\b|\bKO\b', re.I),
   R=re.compile(r'seizure|\bPTZ\b|pentylenetetrazol|kindling|epilep|convuls', re.I)),
}
# the same decisive paper held under another identifier (checked by file name and by the file naming its own PMC id)
ALIAS = {'PMC6990504': '32000863', 'PMC13343157': '42422765', 'PMC13684411': '42909904', 'PPR1015434': '42909904 (preprint of the decisive paper, same authors)'}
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
files = collections.Counter(); seen = set(); docs_text = set(); docs_wwox = set()
lev = {c: collections.defaultdict(lambda: {'L1': 0, 'L2': 0, 'L3': 0, 'win': ''}) for c in CLAIMS}
for D in DIRS:
    for r, ds, fs in os.walk(os.path.join(ROOT, D)):
        for f in fs:
            p = os.path.join(r, f); rel = os.path.relpath(p, ROOT); ext = os.path.splitext(f)[1].lower(); files['all_files'] += 1
            if ext not in TEXT and ext != '.pdf': files['not_searchable_type'] += 1; continue
            t = to_text(p)
            if not t or len(t) < 200: files['no_text'] += 1; continue
            h = hashlib.md5(t.encode('utf8', 'ignore')).hexdigest()
            if h in seen: files['duplicate_text'] += 1; continue
            seen.add(h); files['text_files_examined'] += 1; k = key(rel); docs_text.add(k)
            wpos = [m.start() for m in W.finditer(t)]
            if not wpos: continue
            files['text_files_mentioning_wwox'] += 1; docs_wwox.add(k)
            for c, d in CLAIMS.items():
                ipos = [m.start() for m in d['I'].finditer(t)]
                if not ipos: continue
                e = lev[c][k]; e['L1'] += 1
                near = [i for i in ipos if any(abs(i - w) < 1500 for w in wpos)]
                if not near: continue
                e['L2'] += 1
                for i in near:
                    win = t[max(0, i - 1500): i + 1500]
                    if d['S'].search(win) and d['R'].search(win):
                        e['L3'] += 1
                        if not e['win']: e['win'] = re.sub(r'\s+', ' ', t[max(0, i - 200): i + 300])
json.dump({'files': files, 'distinct_docs_text': len(docs_text), 'distinct_docs_wwox': len(docs_wwox)}, open(OUT + '_den.json', 'w'))
summ = {}
with open(OUT + '_candidates.tsv', 'w') as o, open(OUT + '_windows.tsv', 'w') as ow:
    o.write('claim\tdoc\tL1_files\tL2_files\tL3_files\talias_of_decisive_paper\n'); ow.write('claim\tdoc\twindow\n')
    for c, d in CLAIMS.items():
        selfk = 'PMID' + d['self']; L = collections.Counter(); selfal = {a for a, v in ALIAS.items() if v.startswith(d['self'])}
        for k, e in lev[c].items():
            L['L1'] += 1; L['L2'] += e['L2'] > 0; L['L3'] += e['L3'] > 0
            if e['L3'] > 0 and k != selfk:
                al = 'alias_of_decisive_paper' if any(a in k for a in selfal) else '-'
                o.write(f"{c}\t{k}\t{e['L1']}\t{e['L2']}\t{e['L3']}\t{al}\n"); ow.write(f"{c}\t{k}\t{e['win']}\n"); L['L3_excl_self'] += 1; L['L3_excl_alias'] += (al == '-')
        summ[c] = dict(L)
print(json.dumps({'files': dict(files), 'distinct_docs_text': len(docs_text), 'distinct_docs_wwox': len(docs_wwox), 'claims': summ}, indent=1))
