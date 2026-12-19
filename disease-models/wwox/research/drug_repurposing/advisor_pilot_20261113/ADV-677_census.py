#!/usr/bin/env python3
"""ADV-677: how many distinct papers (and groups) carry the decisive numbers of the five cards that hold a driving assertion?
COUNTING AND CLASSIFYING SOURCES ONLY: no ranking change, no judgement of quality, no figure opened. Independence here means PROVENANCE ONLY, and only what the held records show:
  same paper      = the same PMID cited by more than one assertion or card
  same group      = two papers share at least one author (surname + first initial) from the held author lists; institutions and funding are not extracted
  independent     = no shared author AND no shared paper; this proves nothing about collaboration or funding the held lists do not show
Usage: python3 -I ADV-677_census.py <repo root> <out.tsv>"""
import json, re, csv, glob, sys, collections, itertools
ROOT, OUT = sys.argv[1], sys.argv[2]
W = f'{ROOT}/disease-models/wwox'; CARDS = f'{W}/research/drug_repurposing/cards'; FT = f'{ROOT}/files/fulltext'
DRV = {'C01_aav9_wwox': '42422765', 'C04_aav9_endpoint_families': '42422765', 'D01_a51': '42397075', 'E02_ldh_inhibition': '42909904', 'G01_lithium_gsk3': '32000863'}
AUTH_XML = {'42422765': 'PMID42422765_Obeid2026_PMC_2026-09-27.xml', '42909904': 'PMID42909904_PMC13684411.xml', '32000863': 'PMID32000863_Cheng2020_PMC.xml', '34268881': 'PMID34268881_Steinberg2021_PMC.xml'}
# 42397075: no JATS held; the author line of the held layout text (PMID42397075_Steinberg2026_OUP-AM_layout.txt, header) was read by eye
AUTH_HAND = {'42397075': ['Steinberg D', 'Zonca A', 'Abdellatif D', 'Rosh I', 'Kustanovich I', 'Hidmi O', 'Manenti C', 'Maroun K', 'Stern S', 'Davila-Velderrain J', 'Aqeilan R']}
def authors(pm):
    if pm in AUTH_HAND: return set(AUTH_HAND[pm])
    t = open(f'{FT}/{AUTH_XML[pm]}', errors='ignore').read(); cg = re.search(r'<contrib-group.*?</contrib-group>', t, re.S).group(0); out = set()
    for c in re.findall(r'<contrib\b.*?</contrib>', cg, re.S):
        if 'contrib-type="author"' in c[:80]:
            s = re.search(r'<surname>(.*?)</surname>', c); g = re.search(r'<given-names>(.*?)</given-names>', c)
            if s: out.add(f"{s.group(1)} {(g.group(1)[:1] if g else '')}")
    return out
def papers(a):
    txt = ' '.join(str(a.get(k, '')) for k in ('source', 'locator', 'receipt_reference', 'receipt')); t2 = re.sub(r'FTR-\d{8}-(\d+)-\d+', r' \1 ', txt)
    return set(re.findall(r'PMID\s?(\d{7,8})', txt)) | {p for p in re.findall(r'(?<![\d-])(\d{8})(?!\d)', t2) if p[0] in '234' and not p.startswith('2026')}  # 2026xxxx tokens are dates in file names, not PMIDs
rows = []; support = {}
for card, drvpaper in DRV.items():
    d = json.load(open(f'{CARDS}/{card}.card.json')); inp = d['input']; st = {c['assertion_id']: c['status'] for c in d.get('comparisons', [])}
    A = ([inp['disease_assertion']] if isinstance(inp.get('disease_assertion'), dict) else []) + [a for a in inp.get('disease_assertions', []) if isinstance(a, dict)] + [a for a in inp.get('drug_assertions', []) if isinstance(a, dict)]
    on = [a for a in A if drvpaper in papers(a)]; off = [a for a in A if drvpaper not in papers(a)]
    drv = [a for a in A if st.get(a['id'], '-') not in ('-', 'UNRESOLVED')]
    other_papers = sorted({p for a in off for p in papers(a)} - {drvpaper})
    support[card] = d['input']['p4_card']['scope_of_checks'].get('support_and_replication', '')
    rows.append((card, drvpaper, len(A), len(drv), len(on), len(off), collections.Counter(st.get(a['id'], '-') for a in off), other_papers))
G = {p: authors(p) for p in set(DRV.values()) | {'34268881'}}
with open(OUT, 'w') as o:
    o.write('card\tpaper_carrying_decisive_numbers\tassertions\tdriving\tassertions_on_that_paper\tassertions_on_other_sources\tstatus_of_those_other_assertions\tother_pmids_cited\tcard_states_about_replication\n')
    for r in rows: o.write('\t'.join([r[0], r[1], str(r[2]), str(r[3]), str(r[4]), str(r[5]), json.dumps(dict(r[6])), ','.join(r[7]) or '-', re.sub(r'\s+', ' ', support[r[0]])[:160]]) + '\n')
print('Population: the 5 cards holding a driving assertion (13 driving assertions, ADV-675); decisive paper per card from the driving assertions\' own sources')
for r in rows: print(f'{r[0]}: decisive paper PMID {r[1]}; {r[3]} driving of {r[2]} assertions; {r[4]} on that paper, {r[5]} on other sources (statuses {dict(r[6])}); other PMIDs cited: {len(r[7])}')
print('Distinct decisive papers across the 5 cards:', len(set(DRV.values())), sorted(set(DRV.values())))
print('Same paper cited by two cards:', [p for p, c in collections.Counter(DRV.values()).items() if c > 1])
def share(a, b):
    out = set()
    for x in G[a]:
        for y in G[b]:
            sx, ix = x.rsplit(' ', 1) if ' ' in x and x.rsplit(' ', 1)[1] else (x.strip(), ''); sy, iy = y.rsplit(' ', 1) if ' ' in y and y.rsplit(' ', 1)[1] else (y.strip(), '')
            if sx.strip() == sy.strip() and (not ix or not iy or ix == iy): out.add(sx.strip())
    return out
print('Shared authors between papers (surname equal, and first initial equal where both are recorded; the JATS given-names of one paper were not parsed, so an empty initial matches any):')
for a, b in itertools.combinations(sorted(G), 2):
    s = share(a, b)
    if s: print(f'  {a} and {b}: {sorted(s)}')
dec = sorted(set(DRV.values()))
print('Pairs of decisive papers with NO shared author:', [(a, b) for a, b in itertools.combinations(dec, 2) if not share(a, b)])
print('Pairs of decisive papers WITH a shared author:', [(a, b) for a, b in itertools.combinations(dec, 2) if share(a, b)])
