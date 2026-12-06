#!/usr/bin/env python3
"""ADV-572: how many repository lines that carry a PMID rest on review-typed papers only?

Corpora (fixed in PREREGISTRATION_ADV572_20261206.md, amended once before any count, see RESULT):
  A  claim_registry_current.md, working_model_current.md, discovery_ledger_current.md, dismissal_ledger_current.md
     (assertion surfaces; the paper registry and the tracking log catalogue papers and are excluded)
  B  disease-models/wwox/research/drug_repurposing/continuous_compounds/**/*.md
  C  every open_questions_map.tsv
Unit: one line with at least one PMID written as PMID<n>, PMID:<n>, PMID <n> or a list after one PMID.
Publication types: NCBI E-utilities efetch (PMIDs only are sent). Review-typed = Review or Systematic Review.
Outputs (to the folder given as argument): pmid_pubtypes.tsv, census_lines.tsv, census_summary.txt, sample_review_only.tsv
Run from the repository root:  python3 -I <this file> <out dir>
"""
import glob
import random
import re
import subprocess
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

OUT = sys.argv[1]
REG = 'disease-models/wwox/registries/'
A = [REG + n for n in ('claim_registry_current.md', 'working_model_current.md',
                       'discovery_ledger_current.md', 'dismissal_ledger_current.md')]
tracked = subprocess.run(['git', 'ls-files'], capture_output=True, text=True, check=True).stdout.split('\n')
A = [f for f in A if f in tracked] + [f for f in tracked if f.endswith('discovery_ledger_current.md') or f.endswith('dismissal_ledger_current.md')]
A = sorted(set(A))
B = [f for f in tracked if '/continuous_compounds/' in f and f.endswith('.md')]
C = [f for f in tracked if f.endswith('open_questions_map.tsv')]
CORP = {'A_assertion_registries': A, 'B_compound_cards': B, 'C_open_questions': C}

pm_re = re.compile(r'PMIDs?[:\s]*((?:\d{6,8})(?:\s*(?:,|;|/|and|&)\s*(?:PMID[:\s]*)?\d{6,8})*)', re.I)
lines = []  # corpus, file, lineno, pmids, text
for cname, files in CORP.items():
    for f in files:
        for n, line in enumerate(open(f, encoding='utf-8', errors='replace').read().split('\n'), 1):
            ids = sorted({x for m in pm_re.finditer(line) for x in re.findall(r'\d{6,8}', m.group(1))})
            if ids:
                lines.append((cname, f, n, ids, line))
allp = sorted({p for l in lines for p in l[3]})
print('lines with a PMID', len(lines), '| unique PMIDs', len(allp))

types = {}
for i in range(0, len(allp), 150):
    chunk = allp[i:i + 150]
    url = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id=' + ','.join(chunk)
    req = urllib.request.Request(url, headers={'User-Agent': 'literature-check/1.0'})
    data = urllib.request.urlopen(req, timeout=120).read()
    for art in ET.fromstring(data).iter('PubmedArticle'):
        pid = art.findtext('.//PMID')
        types[pid] = [t.text for t in art.iter('PublicationType')]
    time.sleep(0.5)
with open(OUT + '/pmid_pubtypes.tsv', 'w') as fh:
    fh.write('pmid\tpublication_types\n')
    for p in allp:
        fh.write('%s\t%s\n' % (p, ';'.join(types[p]) if p in types else 'NOT_RETURNED'))

REV = {'Review', 'Systematic Review'}


def is_rev(p):
    return p in types and bool(REV & set(types[p]))


summary = []
rows = []
sample_pool = []
for cname in CORP:
    L = [l for l in lines if l[0] == cname]
    known = [l for l in L if all(p in types for p in l[3])]
    allrev = [l for l in known if all(is_rev(p) for p in l[3])]
    anyrev = [l for l in known if any(is_rev(p) for p in l[3])]
    summary.append('%s\tlines_with_PMID=%d\tall_PMIDs_typed=%d\treview_only=%d (%.1f%%)\tany_review=%d (%.1f%%)' % (
        cname, len(L), len(known), len(allrev), 100.0 * len(allrev) / max(1, len(known)), len(anyrev), 100.0 * len(anyrev) / max(1, len(known))))
    sample_pool += [(cname,) + l[1:] for l in allrev]
for l in lines:
    rows.append('\t'.join([l[0], '%s:%d' % (l[1], l[2]), ','.join(l[3]),
                           'review_only' if all(is_rev(p) for p in l[3]) else ('any_review' if any(is_rev(p) for p in l[3]) else 'no_review')]))
open(OUT + '/census_lines.tsv', 'w').write('corpus\tfile:line\tpmids\tclass\n' + '\n'.join(rows) + '\n')
unique_review = sorted({p for p in allp if is_rev(p)})
summary.append('unique PMIDs=%d | review-typed=%d | not returned by efetch=%d' % (len(allp), len(unique_review), sum(1 for p in allp if p not in types)))
open(OUT + '/census_summary.txt', 'w').write('\n'.join(summary) + '\n')
print('\n'.join(summary))
random.Random(572).shuffle(sample_pool)
with open(OUT + '/sample_review_only.tsv', 'w') as fh:
    fh.write('corpus\tfile:line\tpmids\ttypes\twindow\n')
    for c, f, n, ids, text in sample_pool[:30]:
        m = pm_re.search(text)
        w = ' '.join(text[max(0, m.start() - 420):m.end() + 160].split())
        fh.write('%s\t%s:%d\t%s\t%s\t%s\n' % (c, f, n, ','.join(ids), '|'.join(','.join(types[p]) for p in ids), w))
print('sample written:', min(30, len(sample_pool)), 'of', len(sample_pool))
