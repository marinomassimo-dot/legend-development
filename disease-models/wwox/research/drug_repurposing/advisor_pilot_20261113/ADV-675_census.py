#!/usr/bin/env python3
"""ADV-675: where do the repurposing cards' quantitative assertions rest on figures, and does a receipt declare the figures read?
CENSUS ONLY: no figure is opened; nothing is read from a held paper. Inputs: cards/*.card.json (both assertion schemas) and registries/fulltext_read_receipts.jsonl.
Definitions (mechanical proxies, stated because 'decisive' is a judgement):
  assertion      = every dict in input.disease_assertion (singular), input.disease_assertions (plural), input.drug_assertions
  quantitative   = measured_result_note contains a digit
  driving        = the card's comparisons[] gives the assertion a status other than UNRESOLVED (the proxy for 'decisive'; absent comparisons = not driving)
  figure-located = locator/source/receipt text names a figure, suppl. figure or panel
  receipt status = best 'figures' coverage across the receipts (a) cited on the assertion by FTR id, (b) on any paper whose PMID appears in the assertion text; read > captions_only > not_read
Usage: python3 -I ADV-675_census.py <path to disease-models/wwox> <out.tsv>"""
import json, glob, re, sys, collections
W, OUT = sys.argv[1], sys.argv[2]
R = {}; BY = collections.defaultdict(list)
for l in open(f'{W}/registries/fulltext_read_receipts.jsonl'):
    if l.strip().startswith('{'):
        r = json.loads(l); R[r['event_id']] = r; BY[re.sub(r'\D', '', str(r['study_id']))[-8:]].append(r)
rank = {'read': 3, 'captions_only': 2, 'not_read': 1}
def best(rs):
    v = [r['coverage'].get('figures', '') for r in rs]
    return max(v, key=lambda x: rank.get(x, 0)) if v else 'NONE'
FIG = re.compile(r'\b(fig|figure|suppl\.? ?fig|panel)\b', re.I)
rows = []; cards = sorted(glob.glob(f'{W}/research/drug_repurposing/cards/*.card.json'))
for f in cards:
    d = json.load(open(f)); inp = d['input']; stem = f.split('/')[-1].replace('.card.json', '')
    A = []
    if isinstance(inp.get('disease_assertion'), dict): A.append(inp['disease_assertion'])
    A += [a for a in inp.get('disease_assertions', []) if isinstance(a, dict)]
    A += [a for a in inp.get('drug_assertions', []) if isinstance(a, dict)]
    st = {c['assertion_id']: c['status'] for c in d.get('comparisons', [])}
    for a in A:
        txt = ' '.join(str(a.get(k, '')) for k in ('locator', 'source', 'receipt_reference', 'receipt'))
        ids = re.findall(r'FTR-\d{8}-\d+-\d+', txt)
        pms = set(re.findall(r'(?<!\d)(\d{7,8})(?!\d)', txt)) | {re.search(r'FTR-\d{8}-(\d+)-', i).group(1)[-8:] for i in ids}
        rows.append(dict(card=stem, id=a['id'], quant=bool(re.search(r'\d', str(a.get('measured_result_note', '')))),
                         drive=st.get(a['id'], '-') not in ('-', 'UNRESOLVED'), fig=bool(FIG.search(txt)),
                         direct=best([R[i] for i in ids if i in R]) if ids else 'NO_ID',
                         paper=best([r for p in pms for r in BY.get(p, [])]) if pms else 'NO_PMID'))
C = collections.Counter
print(f'Population: {len(cards)} card files (their {len(cards)} packet files repeat them), {len(rows)} assertions, {len({r["card"] for r in rows})} cards with at least one assertion')
print('Receipts: %d events in fulltext_read_receipts.jsonl' % len(R))
for name, sel in (('all assertions', lambda r: True), ('quantitative (digit in measured_result_note)', lambda r: r['quant']),
                  ('figure-located', lambda r: r['fig']), ('driving (decisive proxy)', lambda r: r['drive']),
                  ('driving AND quantitative', lambda r: r['drive'] and r['quant']), ('quantitative AND figure-located', lambda r: r['quant'] and r['fig'])):
    S = [r for r in rows if sel(r)]
    print(f'[{name}] n={len(S)} cards={len({r["card"] for r in S})} | receipt cited on assertion, best figures status: {dict(C(r["direct"] for r in S))} | any receipt on any cited paper: {dict(C(r["paper"] for r in S))}')
with open(OUT, 'w') as o:
    o.write('card\tassertions\tquantitative\tfigure_located\tdriving\tno_receipt_id\tdirect_read\tdirect_captions_only\tdirect_not_read\n')
    for k in sorted({r['card'] for r in rows}):
        S = [r for r in rows if r['card'] == k]
        o.write('\t'.join(map(str, [k, len(S), sum(r['quant'] for r in S), sum(r['fig'] for r in S), sum(r['drive'] for r in S), sum(r['direct'] == 'NO_ID' for r in S), sum(r['direct'] == 'read' for r in S), sum(r['direct'] == 'captions_only' for r in S), sum(r['direct'] == 'not_read' for r in S)])) + '\n')
