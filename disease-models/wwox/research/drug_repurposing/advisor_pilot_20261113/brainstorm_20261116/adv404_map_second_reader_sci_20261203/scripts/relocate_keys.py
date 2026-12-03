#!/usr/bin/env python3
"""ADV-404: find the current line numbers of the lines cited by ADV-401, and any lines inserted inside a cited range.
Usage: python3 -I relocate_keys.py <brainstorm_dir> <adv401_dir>
Prints, for each key, old ranges -> new matched span, and the current lines inside the span that were not cited before
(candidates for the new keys.tsv)."""
import csv, os, re, sys

bdir, d401 = sys.argv[1:3]
keys = {r['key']: r for r in csv.DictReader(open(os.path.join(d401, 'scripts/keys.tsv')), delimiter='\t')}
txt = open(os.path.join(d401, 'CITED_LINES.md'), encoding='utf-8').read()
for blk in re.split(r'\n## ', txt)[1:]:
    k = blk.split(':')[0]
    r = keys[k]
    if r['file_glob'] == 'PORTFOLIO':
        continue
    path = os.path.join(bdir, r['file_glob'])
    cur = open(path, encoding='utf-8').read().split('\n')
    pos = {}
    for i, l in enumerate(cur, 1):
        pos.setdefault(l.strip(), []).append(i)
    old = re.findall(r'^L(\d+): (.*)$', blk, re.M)
    oldset = set(t.strip() for _, t in old)
    found = []
    for n, t in old:
        # nearest current occurrence to the old number
        c = pos.get(t.strip())
        if c:
            found.append(min(c, key=lambda x: abs(x - int(n))))
    if not found:
        print('%s: nothing found' % k)
        continue
    lo, hi = min(found), max(found)
    print('%s | old %s | now spans L%d-L%d' % (k, r['ranges'], lo, hi))
    for i in range(lo, hi + 1):
        t = cur[i - 1].strip()
        if t and t not in oldset:
            print('    new/changed L%d: %s' % (i, t[:160]))
