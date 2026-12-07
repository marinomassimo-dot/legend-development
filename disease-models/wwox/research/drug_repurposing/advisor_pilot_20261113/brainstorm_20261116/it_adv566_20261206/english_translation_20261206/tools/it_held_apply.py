"""Apply held ops (refused by record_scoped_edit for NESTED_RECORD / ANCHOR_*) by exact, unique line match, verified.
Usage: held_apply.py check|apply"""
import glob, json, re, sys, collections
T = '/home/desktop/.claude/jobs/0dc581ca/tmp/'
W = '/home/desktop/legend-development/.claude/worktrees/it47-g01-it52q01-20261206/disease-models/wwox/'
F = {'claim': 'registries/claim_registry_current.md', 'paper': 'registries/paper_registry_current.md',
     'therapeutic': 'research/therapeutic_hypotheses_ledger_current.md', 'discovery': 'research/discovery_ledger_current.md',
     'queue': 'research/full_text_queue_current.md'}
mode = sys.argv[1]
stat = collections.Counter()
for kind, rel in F.items():
    ops = []
    for f in sorted(glob.glob(T + '*held_%s.json' % kind)):
        try:
            for h in json.load(open(f, encoding='utf-8')):
                ops.append((f.split('/')[-1], h['reason'], h['op']))
        except Exception:
            pass
    if not ops:
        continue
    text = open(W + rel, encoding='utf-8').read()
    lines = text.split('\n')
    done = 0
    for src, reason, o in ops:
        old, new = o['old'], o['new']
        if o.get('op') != 'replace-within' or not old:
            stat[kind + ' skipped-op'] += 1; continue
        if old == new:
            stat[kind + ' same'] += 1; continue
        hits = [i for i, l in enumerate(lines) if old in l]
        if len(hits) == 0:
            stat[kind + ' absent(already done?)'] += 1; continue
        if len(hits) > 1:
            stat[kind + ' ambiguous'] += 1
            print('AMBIGUOUS', kind, src, old[:80]); continue
        i = hits[0]
        lines[i] = lines[i].replace(old, new, 1)
        stat[kind + ' applied'] += 1; done += 1
    if mode == 'apply' and done:
        open(W + rel, 'w', encoding='utf-8').write('\n'.join(lines))
print(dict(stat))
