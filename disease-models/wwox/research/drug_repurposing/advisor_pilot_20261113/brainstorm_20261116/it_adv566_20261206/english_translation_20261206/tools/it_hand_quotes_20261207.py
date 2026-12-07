import sys
W = '/home/desktop/legend-development/.claude/worktrees/it47-g01-it52q01-20261206/disease-models/wwox/'
P = [
 ('registries/claim_registry_current.md', '*in costrutti di fusione GST-WW*', '*in GST-WW fusion constructs*'),
 ('registries/claim_registry_current.md', '*cinque varianti (dati su cellule di paziente e saggi in vitro)*', '*five variants (data on patient cells and in vitro assays)*'),
 ('registries/claim_registry_current.md', '*proteina non rilevata al Western blot*', '*protein not detected on Western blot*'),
 ('research/therapeutic_hypotheses_ledger_current.md', '«l\'unico dato di spettroscopia cerebrale umana ... lattato "estremamente basso"»', '«the only human brain spectroscopy datum ... lactate "extremely low"»'),
 ('research/discovery_ledger_current.md', '«Riusa come propria Fig. 3B dati dal paper ritirato»', '«reuses as its own Fig. 3B data from the retracted paper»'),
 ('research/discovery_ledger_current.md', 'corroborato dal full-text di Tochigi Y et al. 2019', 'corroborated by the full text of Tochigi Y et al. 2019'),
]
mode = sys.argv[1]
texts = {}
bad = 0
for f, o, n in P:
    t = texts.setdefault(f, open(W + f, encoding='utf-8').read())
    c = t.count(o)
    if c != 1:
        print('COUNT', c, f, o[:60]); bad += 1; continue
    texts[f] = t.replace(o, n, 1)
print('pairs', len(P), 'problems', bad)
if mode == 'apply' and not bad:
    for f, t in texts.items():
        open(W + f, 'w', encoding='utf-8').write(t)
    print('written')
