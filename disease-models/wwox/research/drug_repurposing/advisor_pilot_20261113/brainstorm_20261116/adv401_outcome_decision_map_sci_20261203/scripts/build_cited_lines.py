#!/usr/bin/env python3
"""Build CITED_LINES.md for ADV-401: verbatim line ranges for every key used in the map.
Usage: python3 -I build_cited_lines.py <brainstorm_dir> <portfolio_tsv> <map.md> <keys.tsv> <out.md>
Fails if a key used in the map is not defined; reports defined keys the map does not use."""
import re, sys, hashlib, csv, os

bdir, port, mapf, keysf, out = sys.argv[1:6]
keys = {}
for r in csv.DictReader(open(keysf), delimiter='\t'):
    keys[r['key']] = r
used = set()
for m in re.finditer(r'\[(?:E|P):([A-Za-z0-9,]+)\]', open(mapf).read()):
    used.update(m.group(1).split(','))
undefined = used - set(keys)
unused = set(keys) - used
if undefined:
    sys.exit('UNDEFINED KEYS: %s' % sorted(undefined))
lines_out = ['# Cited lines for the ADV-401 map (verbatim, with locators)\n',
             'Each block gives the file name, the line numbers and the source text exactly as held on 2026-12-03. Keys match the tags in the map. Unused keys are omitted.\n']
for k in sorted(used):
    r = keys[k]
    lines_out.append('\n## %s: %s\n' % (k, r['label']))
    if r['file_glob'] == 'PORTFOLIO':
        ids = r['ranges'].split(',')
        rows = list(csv.reader(open(port), delimiter='\t'))
        ix = {h: i for i, h in enumerate(rows[0])}
        for row in rows[1:]:
            if row[0] in ids:
                lines_out.append('- **%s** | status: %s | resume_when: %s\n' % (row[0], row[ix['status']], row[ix['resume_when']][:600]))
        continue
    path = os.path.join(bdir, r['file_glob'])
    data = open(path, encoding='utf-8').read().split('\n')
    digest = hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]
    lines_out.append('File `%s` (sha256 %s...)\n' % (os.path.basename(path), digest))
    for rng in r['ranges'].split(';'):
        a, _, b = rng.partition('-')
        a = int(a)
        b = int(b or a)
        for n in range(a, b + 1):
            if n - 1 < len(data) and data[n - 1].strip():
                lines_out.append('L%d: %s\n' % (n, data[n - 1]))
open(out, 'w', encoding='utf-8').write('\n'.join(lines_out))
print('keys used', len(used), '| defined but not tagged:', sorted(unused))
