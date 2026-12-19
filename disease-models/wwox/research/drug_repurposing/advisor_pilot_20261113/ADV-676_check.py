#!/usr/bin/env python3
"""ADV-676: for each of the 13 driving assertions (ADV-675), does the repository's own reading record NAME the panel the number needs?
LEDGER AND CARD READING ONLY: no figure is opened; only strings in receipts, manifests and cards are tested, and file existence is checked (not file content).
Sources tested per assertion, kept apart: (A) figure-surface manifest entries cited in the assertion's locator; (B) receipts cited on the assertion; (C) sibling receipts of the same paper NOT cited.
Expected-panel token per assertion is the panel the card itself names (hand-set below from the locator); a match means the token occurs in the anchor or snippet of an entry, or in a receipt's evidence_basis.
Usage: python3 -I ADV-676_check.py <repo root> <out.tsv>"""
import json, re, sys, os, glob
ROOT, OUT = sys.argv[1], sys.argv[2]
W = f'{ROOT}/disease-models/wwox'
R = {}
for l in open(f'{W}/registries/fulltext_read_receipts.jsonl'):
    if l.strip().startswith('{'):
        r = json.loads(l); R[r['event_id']] = r
S = lambda x: re.sub(r'\s+', ' ', str(x))
EXP = {  # assertion id -> (paper, expected panel token regex, human label)
 'DR-C01-001': ('42422765', r'7E', 'Figure 7E'), 'DR-AAV-SURV-HD': ('42422765', r'3B|panel B', 'Figure 3B'), 'DR-AAV-SURV-LD': ('42422765', r'3B|panel B', 'Figure 3B'),
 'DR-AAV-WT-HD': ('42422765', r'3C|panels C and D', 'Figure 3C/3D'), 'DR-AAV-WT-LD': ('42422765', r'3C|panels C and D', 'Figure 3C/3D'),
 'DR-AAV-GLU10-HD': ('42422765', r'3E|E to H|E-H|E–H', 'Figure 3E'), 'DR-AAV-GLU10-LD': ('42422765', r'3E|E to H|E-H|E–H', 'Figure 3E'),
 'DR-AAV-MOTOR-HD': ('42422765', r'S4A|Figure S4', 'Supp. Fig. S4'), 'DR-AAV-MOTOR-LD': ('42422765', r'S4A|Figure S4', 'Supp. Fig. S4'),
 'DR-AAV-GFAP-P5HD': ('42422765', r'S8.{0,25}panel I|S8I', 'Supp. Fig. S8I'), 'DR-D01-001': ('42397075', r'7F', 'Supp. Fig. 7F'),
 'DR-E02-GEN-001': ('42909904', r'5E', 'Figure 5E'), 'DR-LI-001': ('32000863', r'7d', 'Figure 7d lower (null) panel')}
rows = []
for f in sorted(glob.glob(f'{W}/research/drug_repurposing/cards/*.card.json')):
    d = json.load(open(f)); inp = d['input']; card = os.path.basename(f).replace('.card.json', '')
    A = ([inp['disease_assertion']] if isinstance(inp.get('disease_assertion'), dict) else []) + [a for a in inp.get('disease_assertions', []) if isinstance(a, dict)] + [a for a in inp.get('drug_assertions', []) if isinstance(a, dict)]
    for a in A:
        if a['id'] not in EXP: continue
        paper, tok, label = EXP[a['id']]
        txt = ' '.join(str(a.get(k, '')) for k in ('locator', 'source', 'receipt_reference', 'receipt'))
        ids = re.findall(r'FTR-\d{8}-\d+-\d+', txt)
        man = json.load(open(f'{W}/research/deepdive_manifests/PMID{paper}.json'))['verbatim_locators']['entries']
        idx = []
        m = re.search(r'entries\[([^\]]+)\](?:,\s*\[(\d+)\])*', str(a.get('locator', '')))
        for g in re.findall(r'\[(\d+)\]', str(a.get('locator', ''))): idx.append(int(g))
        figs = []
        for i in idx:
            e = man[i]
            if e['surface'] == 'figure' and re.search(tok, S(e['anchor']) + ' ' + S(e['snippet']), re.I):
                art = e['artifact']; figs.append(f"manifest[{i}] {e['panel_text_relation']} artifact_exists={os.path.exists(os.path.join(ROOT, art)) or os.path.exists(os.path.join(ROOT, 'files', art.split('files/',1)[-1]))}")
        cited = [i for i in ids if i in R and re.search(tok, ' '.join(S(x) for x in R[i]['evidence_basis']), re.I)]
        sib = [k for k, r in R.items() if str(r['study_id']).endswith(paper) and k not in ids and re.search(tok, ' '.join(S(x) for x in r['evidence_basis']), re.I)]
        cited_all = {i: R[i]['coverage'].get('figures') for i in ids if i in R}
        rows.append((card, a['id'], paper, label, '; '.join(figs) or '-', ','.join(cited) or '-', ','.join(sib[:3]) or '-', json.dumps(cited_all)))
with open(OUT, 'w') as o:
    o.write('card\tassertion\tpaper\tpanel_the_number_needs\tfigure_manifest_entries_naming_it\tcited_receipts_naming_it\tuncited_sibling_receipts_naming_it\tcited_receipts_figures_field\n')
    for r in rows: o.write('\t'.join(r) + '\n')
n = len(rows); a = sum(1 for r in rows if r[4] != '-'); b = sum(1 for r in rows if r[5] != '-'); c = sum(1 for r in rows if r[4] == '-' and r[5] == '-')
print(f'Population: the {n} driving assertions of ADV-675 (5 cards, 4 papers).')
print(f'panel named in a cited figure-surface manifest entry: {a} of {n}; in a receipt cited on the assertion: {b} of {n}; in neither: {c} of {n}; named only by an uncited sibling receipt: {sum(1 for r in rows if r[4]=="-" and r[5]=="-" and r[6]!="-")} of {n}')
print(f'cited receipt does not itself name the panel (the manifest or an uncited receipt does): {sum(1 for r in rows if r[5]=="-")} of {n}')
