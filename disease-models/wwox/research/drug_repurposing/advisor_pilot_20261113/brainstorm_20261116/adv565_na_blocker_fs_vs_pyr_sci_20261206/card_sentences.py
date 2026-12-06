"""ADV-565: list the sentences that make the ADV-562 NA_STATE_INTERNEURON regex fire, per card,
plus the six named blockers if the regex did not flag them. Read-only toward the cards.
usage: card_sentences.py <continuous_compounds dir> <census json from census_premise_classes.py>
"""
import re, os, sys, json
root = sys.argv[1]
rx = re.compile(r'(sodium|Na).{0,80}(interneuron|fast-spiking|PV)|(interneuron|fast-spiking|PV).{0,80}(sodium|Na-channel|use-dependent)|Nav1\.1|SCN1A', re.I)
cards = json.load(open(sys.argv[2]))
names = [c for c, v in cards.items() if 'NA_STATE_INTERNEURON' in v]
extra = [c for c in ['carbamazepine', 'lamotrigine', 'phenytoin', 'rufinamide', 'lacosamide', 'cannabidivarin'] if c not in names]
print('N flagged', len(names), 'extra named blockers not flagged:', extra)
for c in names + extra:
    hits = []
    for dp, dn, fn in os.walk(os.path.join(root, c)):
        for f in sorted(fn):
            if not f.endswith('.md'):
                continue
            p = os.path.join(dp, f)
            for i, l in enumerate(open(p, encoding='utf8'), 1):
                for s in re.split(r'(?<=[.!?])\s+', l):
                    if rx.search(s):
                        hits.append((os.path.relpath(p, root), i, s.strip()[:400]))
    print('\n##', c, '(extra)' if c in extra else '', len(hits))
    for h in hits:
        print(f'  {h[0]}:{h[1]}: {h[2]}')
