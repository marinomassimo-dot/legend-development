#!/usr/bin/env python3
"""ADV-572 check 3: does any held full text join WWOX/WOREE and cannabidiol within 500 characters?

Corpus: every file under the held full-text folder (argument 1) whose text contains WWOX, Wwox, WOX1 or WOREE.
Strings: cannabidiol, \\bCBD\\b, Epidiolex, Epidyolex, Epidiolex-like synonyms are not expanded.
Output (stdout): per file with a window, file name, number of windows, first window (<= 400 chars).
Run: python3 -I <this file> <fulltext dir>
"""
import glob
import os
import re
import sys

root = sys.argv[1]
ww = re.compile(r'WWOX|Wwox|WOX1|WOREE')
cb = re.compile(r'cannabidiol|\bCBD\b|Epidiolex|Epidyolex', re.I)
n_files = n_ww = 0
hits = []
for f in sorted(glob.glob(os.path.join(root, '**', '*'), recursive=True)):
    if not os.path.isfile(f):
        continue
    n_files += 1
    t = open(f, encoding='utf-8', errors='replace').read()
    if not ww.search(t):
        continue
    n_ww += 1
    wins = []
    for m in cb.finditer(t):
        lo, hi = max(0, m.start() - 500), m.end() + 500
        if ww.search(t[lo:hi]):
            wins.append(' '.join(re.sub(r'<[^>]+>', ' ', t[max(0, m.start() - 200):m.end() + 200]).split()))
    if wins:
        hits.append((os.path.basename(f), len(wins), wins[0][:400]))
print('files in folder', n_files, '| with a WWOX string', n_ww, '| with a WWOX-cannabidiol window', len(hits))
for h in hits:
    print('%s\t%d\t%s' % h)
