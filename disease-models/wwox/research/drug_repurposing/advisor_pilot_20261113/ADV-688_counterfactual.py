#!/usr/bin/env python3
"""ADV-688: would the order of the ranking change if distinct-paper depth were an input?  A COUNTERFACTUAL, REPORTED; nothing is written to ranking.json.
Reads  ranking_it8_p9_20261029/selections.tsv (the three views and their stored order), units.tsv (groups and the 'replication' text of the W component), coverage/priorities.json (distinct_papers per row).
Step 1 reproduces the CURRENT order from the stored group and the stated tie rule (check: it must equal the stored order, else the script stops).
Step 2 applies each rule and prints the order it gives, even where it agrees.
Rules (one sentence each):
  T  tie-break: inside a group, more distinct papers first; units with no paper count keep their place after those with one; remaining ties as before.
  C  caution: no reordering; mark units that rest on exactly one paper.
  D  demotion: a unit that rests on exactly one paper drops one group (G1>G2a>G2b>G3>G4a>G4b>G5>GU); a unit with no count or no result stays.
  D2 as D, and a unit whose paper count is not computable is treated as resting on one paper.
Paper counts: 'unit' = the replication text in units.tsv (WWOX-system assertions of the unit); 'cover' = union of PMIDs over the unit's coverage rows (priorities.json, listed pertinent assertions); the row-to-unit map below is manual.
Usage: python3 -I ADV-688_counterfactual.py <drug_repurposing dir>"""
import csv, json, re, sys, os, collections
D = sys.argv[1]
GRP = ['G1', 'G2a', 'G2b', 'G3', 'G4a', 'G4b', 'G5', 'GU']
U = {u['unit_id']: u for u in csv.DictReader(open(os.path.join(D, 'ranking_it8_p9_20261029/units.tsv')), delimiter='\t')}
S = list(csv.DictReader(open(os.path.join(D, 'ranking_it8_p9_20261029/selections.tsv')), delimiter='\t'))
P = json.load(open(os.path.join(D, 'coverage/priorities.json')))['priorities']
ROWMAP = {'FAM:CAT:CHEMBL1201333': 'U24', 'FAM:CAT:CHEMBL696': 'U17', 'FAM:CAT:CHEMBL89598': 'U20', 'INT:C01_aav9_wwox': 'U07', 'INT:C04_aav9_endpoint_families': 'U07',
          'INT:D01_a51': 'U10', 'INT:EB-KD-01': 'U15', 'INT:F01_glutamate_receptor_node:tool': 'U21'}
cover = collections.defaultdict(set); nopaper = collections.Counter()
rows_scored = [p for p in P if p['criteria']['evidence_quality_independence']['listed_pertinent_assertions'] > 0]
for p in rows_scored:
    e = p['criteria']['evidence_quality_independence']; u = ROWMAP.get(p['row_id'])
    assert u, p['row_id']
    cover[u] |= set(e['assertions_per_paper']); nopaper[u] += e['assertions_naming_no_paper']
def unit_count(uid):
    w = re.sub(r'\s+', ' ', U[uid]['W_wwox_evidence']); m = re.search(r'replication: (.*)', w); t = m.group(1) if m else ''
    if t.startswith('none recorded: one source paper'): return 1
    m2 = re.match(r'(\d+) papers', t)
    if m2: return int(m2.group(1))
    if t.startswith('not computable'): return None      # a result exists, no PMID in the assertions
    return 0                                           # no result in a WWOX system
def cover_count(uid): return len(cover[uid]) if uid in cover else 0
def key_label(r): return r['intervention']
def current(view):
    rows = [r for r in S if r['view'] == view]
    return sorted(rows, key=lambda r: (GRP.index(r['group']), key_label(r)))
ok = True
for view in ('general', 'partial', 'broad'):
    stored = [r['unit_id'] for r in sorted([r for r in S if r['view'] == view], key=lambda r: int(r['position_in_list']))]
    rep = [r['unit_id'] for r in current(view)]
    print(f'reproduce {view}: stored {stored} | rule {rep} | {"EQUAL" if stored == rep else "DIFFERENT"}')
    ok &= stored == rep
if not ok: print('The current order is not reproduced by group then label; the ties are broken by something else. Stopping before any counterfactual.'); sys.exit(1)
def count(uid, src): return unit_count(uid) if src == 'unit' else (cover_count(uid) if cover_count(uid) else (None if U[uid]['W_wwox_evidence'].find('not computable') >= 0 else 0))
def order(view, rule, src):
    rows = [dict(r) for r in S if r['view'] == view]
    for r in rows:
        c = count(r['unit_id'], src); r['p'] = c; g = GRP.index(r['group'])
        if rule == 'D' and c == 1: g = min(g + 1, len(GRP) - 1)
        if rule == 'D2' and (c == 1 or c is None): g = min(g + 1, len(GRP) - 1)
        r['g2'] = g
    if rule == 'T': return sorted(rows, key=lambda r: (GRP.index(r['group']), -(r['p'] or 0) if r['p'] is not None else 0, key_label(r)))
    return sorted(rows, key=lambda r: (r['g2'], key_label(r)))
out = []
for view in ('general', 'partial', 'broad'):
    for src in ('unit', 'cover'):
        base = [r['unit_id'] for r in current(view)]
        for rule in ('C', 'T', 'D', 'D2'):
            o = order(view, rule, src); ids = [r['unit_id'] for r in o]
            moved = [(r['unit_id'], base.index(r['unit_id']) + 1, i + 1) for i, r in enumerate(o) if base.index(r['unit_id']) != i]
            lab = lambda r: re.sub(r'\s*\(.*', '', r['intervention'])[:28]
            print(f'{view:8s} count={src:5s} rule={rule:2s} top1 {"SAME" if ids[0]==base[0] else "CHANGED"} | order: ' + ' > '.join(f"{r['unit_id']}[{r['p']}]" for r in o) + (f' | moved: {moved}' if moved else ' | no change'))
            out.append((view, src, rule, ids[0] == base[0], ids))
print('\ncurrent orders:')
for view in ('general', 'partial', 'broad'): print(view, ' > '.join(f"{r['unit_id']}:{r['group']}:{re.sub(chr(92)+'s*'+chr(92)+'(.*','',r['intervention'])[:26]}" for r in current(view)))
print('\ncounts per unit (unit | cover | cover rows naming no paper):')
for uid in ['U07', 'U10', 'U15', 'U17', 'U20', 'U21', 'U24', 'U25']: print(uid, unit_count(uid), len(cover[uid]) if uid in cover else 0, nopaper[uid])
# scorability
grouped = [u for u in U.values() if u['general_group'] != 'n/a']
res = [u for u in grouped if unit_count(u['unit_id']) != 0]
print(f"\nunits: {len(U)} rows; {len(grouped)} carry a group; of those {len(res)} have a result in a WWOX system, {sum(1 for u in res if unit_count(u['unit_id']) is not None)} with a computable paper count, {sum(1 for u in res if unit_count(u['unit_id']) is None)} not computable, {len(grouped)-len(res)} have no result (count not applicable)")
sel = {r['unit_id'] for r in S}
print(f"selection views: {len(S)} listed positions over {len(sel)} units; with a computable count: {sum(1 for r in S if unit_count(r['unit_id']) not in (0, None))}; no result: {sum(1 for r in S if unit_count(r['unit_id']) == 0)}; not computable: {sum(1 for r in S if unit_count(r['unit_id']) is None)}")
print(f"coverage record: {len(P)} rows; {len(rows_scored)} carry a pertinent assertion (scored); {len(P)-len(rows_scored)} cannot be scored; its own text: ranking = 'none: no score, no ordering by evidence volume'")
byp = collections.defaultdict(set)
for uid, ps in cover.items():
    for p in ps: byp[p].add(uid)
print(f"\ncoverage count, union over the units with a result: {len(byp)} distinct papers behind {len(cover)} units; papers behind more than one unit: " + ', '.join(f"{p}->{sorted(v)}" for p, v in sorted(byp.items()) if len(v) > 1))
