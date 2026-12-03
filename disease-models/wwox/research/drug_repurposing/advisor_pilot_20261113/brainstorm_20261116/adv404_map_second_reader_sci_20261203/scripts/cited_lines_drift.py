#!/usr/bin/env python3
"""ADV-404: did any line cited by the ADV-401 map change since it was frozen?
Usage: python3 -I cited_lines_drift.py <brainstorm_dir> <adv401_dir>
For each key of ADV-401 keys.tsv (not the portfolio key), every verbatim line of the old
CITED_LINES.md is looked up (stripped) among the lines of the file as held now.
Prints per key: lines, lines no longer present verbatim, file hash changed or not."""
import csv, hashlib, os, re, sys

bdir, d401 = sys.argv[1:3]
keys = {r['key']: r for r in csv.DictReader(open(os.path.join(d401, 'scripts/keys.tsv')), delimiter='\t')}
txt = open(os.path.join(d401, 'CITED_LINES.md'), encoding='utf-8').read()
for blk in re.split(r'\n## ', txt)[1:]:
    k = blk.split(':')[0]
    r = keys[k]
    if r['file_glob'] == 'PORTFOLIO':
        continue
    path = os.path.join(bdir, r['file_glob'])
    cur = open(path, encoding='utf-8').read()
    curset = set(l.strip() for l in cur.split('\n'))
    old = re.findall(r'^L(\d+): (.*)$', blk, re.M)
    miss = [(n, t) for n, t in old if t.strip() not in curset]
    sha = re.search(r'sha256 (\w+)', blk).group(1)
    nsha = hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]
    print('%s | %d lines | not verbatim now: %d | file changed: %s' % (k, len(old), len(miss), sha != nsha))
    for n, t in miss:
        print('    old L%s: %s' % (n, t[:140]))
