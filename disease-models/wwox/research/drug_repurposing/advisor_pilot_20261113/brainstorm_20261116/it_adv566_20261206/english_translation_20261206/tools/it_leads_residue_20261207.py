#!/usr/bin/env python3
"""Translate the Italian bold lead-ins BATCH_20261206_015 missed (IT, 2026-12-07).

Usage: it_leads_residue_20261207.py check|apply   (run from the repository root)

Only the leading bold span changes. A line whose text outside that span is still Italian
(held-chunk residue) is skipped and listed. Keys that scripts read are not in the map.
"""
import re
import sys

FILES = [
    'disease-models/wwox/registries/claim_registry_current.md',
    'disease-models/wwox/registries/paper_registry_current.md',
    'disease-models/wwox/research/therapeutic_hypotheses_ledger_current.md',
    'disease-models/wwox/research/discovery_ledger_current.md',
    'disease-models/wwox/research/full_text_queue_current.md',
]
# (old substring of the lead-in, new substring); applied inside the first **...** of a line only.
PAIRS = [
    ('Tempo-sensibilità', 'Time sensitivity'),
    ('Tag epistemico', 'Epistemic tag'),
    ('Cosa resta', 'What remains'),
    ('Ranking (rivisto', 'Ranking (revised'),
    ('Azione ad alta resa, a costo quasi zero', 'High-yield action, at almost zero cost'),
    ("L'esperimento decisivo, come scritto, rischia un FALSO NEGATIVO",
     'The decisive experiment, as written, risks a FALSE NEGATIVE'),
    ('Allocazione', 'Allocation'),
    ('Aggiornamento 2026-', 'Update 2026-'),
    ('Nuovo dato', 'New datum'),
    ('Dato aggiuntivo da Tochigi 2019 (DATO)', 'Additional datum from Tochigi 2019 (DATO)'),
    ('NESSUNA difference', 'NO difference'),
    ('Contro', 'Against'),
    ('Lo stesso residuo, due sostituzioni, due classi cliniche.',
     'The same residue, two substitutions, two clinical classes.'),
    ('Fatti verificati', 'Verified facts'),
    ('Rischio strutturale', 'Structural risk'),
    ('DATO BIOLOGICO', 'BIOLOGICAL DATO'),
    ('Quantificazione', 'Quantification'),
    ('Impatto sul grafo', 'Impact on the graph'),
    ('crisi metabolica sistemica a P18', 'systemic metabolic crisis at P18'),
    ('Formulazione corretta', 'Correct formulation'),
    ('`n=4` normali e `5` mutanti per sesso', '`n=4` normal and `5` mutants per sex'),
    ('`REVIVAL_TRIGGER` aggiornato', '`REVIVAL_TRIGGER` updated'),
    ('Statement causale, riscritto', 'Causal statement, rewritten'),
]
LEAD = re.compile(r'^(\s*(?:[-*+>]\s+|\d+\.\s+)*(?:[^\w*\s`]+\s+)?)\*\*(.+?)\*\*')
CORE = set('di che il la gli una uno è del della dello dei delle degli nel nella nei nelle sono più anche '
           'questo questa questi queste suo sua suoi loro può possono già ancora senza sulla dalla dal dai '
           'alla agli alle essere stato stata hanno ha tutti tutte ogni così perché quindi cioè quale quali'.split())


def italian(text):
    bare = re.sub(r'`[^`]*`|«[^»]*»|"[^"]*"|\*[^*]+\*', ' ', text)
    return sum(1 for w in re.findall(r"[A-Za-zÀ-ÿ']+", bare.lower()) if w in CORE) >= 2


def main(mode):
    total, skipped, used = 0, [], set()
    for f in FILES:
        lines = open(f, encoding='utf-8').read().split('\n')
        n = 0
        for i, line in enumerate(lines):
            m = LEAD.match(line)
            if not m:
                continue
            span = new = m.group(2)
            for old, en in PAIRS:
                if old == 'Contro':
                    if new.strip().rstrip(':') == old:
                        new = new.replace(old, en)
                        used.add(old)
                elif old in new:
                    new = new.replace(old, en)
                    used.add(old)
            if new == span:
                continue
            if italian(line[m.end():]):
                skipped.append((f.rsplit('/', 1)[1], i + 1, span[:60]))
                continue
            lines[i] = line[:m.start(2)] + new + line[m.end(2):]
            n += 1
            if mode == 'check':
                print(f'  {f.rsplit("/", 1)[1].split("_")[0]}:{i + 1}  {span[:60]!r} -> {new[:60]!r}')
        total += n
        if mode == 'apply' and n:
            open(f, 'w', encoding='utf-8').write('\n'.join(lines))
        print(f.rsplit('/', 1)[1], n)
    print('total', total, 'skipped (Italian body)', len(skipped))
    for s in skipped:
        print('  SKIP', s)
    print('unused pairs', [o for o, _ in PAIRS if o not in used])


if __name__ == '__main__':
    main(sys.argv[1])
