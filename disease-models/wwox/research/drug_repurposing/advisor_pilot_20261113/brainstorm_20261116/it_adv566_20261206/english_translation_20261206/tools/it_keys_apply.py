import json, re, sys
mode = sys.argv[1]
T = '/home/desktop/.claude/jobs/0dc581ca/tmp/'
W = '/home/desktop/legend-development/.claude/worktrees/it47-g01-it52q01-20261206/disease-models/wwox/'
FILES = ['registries/claim_registry_current.md', 'registries/paper_registry_current.md', 'research/therapeutic_hypotheses_ledger_current.md',
         'research/discovery_ledger_current.md', 'research/full_text_queue_current.md']
KEY = re.compile(r'^(\s*(?:[-*>]\s+)*(?:[^\w*\s]+\s+)?)\*\*([^*]{1,90}?)\*\*')
en = json.load(open(T + 'keys_en.json', encoding='utf-8'))
en['Traccia (Track)'] = 'Track'
en['Aggiorna'] = 'Update'
bad = []
for k, v in en.items():
    if v == k:
        continue
    for pat in (r'`[^`]*`', r'\d+(?:[.,]\d+)?', r'\b(?:DATO|NON DATO|INFERENZA|IPOTESI|PREMESSA)\b', r'\b[A-Z]+[_\d][A-Z\d_]*\b'):
        if re.findall(pat, k) != re.findall(pat, v):
            bad.append((k, v)); break
print('map', len(en), 'changed', sum(1 for k, v in en.items() if v != k), 'invariant problems', len(bad))
for b in bad:
    print('  ', b)
tot = 0
for f in FILES:
    lines = open(W + f, encoding='utf-8').read().split('\n')
    n = 0
    for i, l in enumerate(lines):
        m = KEY.match(l)
        if not m:
            continue
        raw = m.group(2)
        k = raw.strip().rstrip(':').strip()
        v = en.get(k)
        if v is None or v == k:
            continue
        suffix = raw[len(raw.rstrip()):]  # trailing space inside bold, unlikely
        colon = ':' if raw.strip().endswith(':') else ''
        newraw = v + colon
        lines[i] = l[:m.start(2)] + newraw + l[m.end(2):]
        n += 1
    print(f.split('/')[-1], n)
    tot += n
    if mode == 'apply':
        open(W + f, 'w', encoding='utf-8').write('\n'.join(lines))
print('total lines', tot)
