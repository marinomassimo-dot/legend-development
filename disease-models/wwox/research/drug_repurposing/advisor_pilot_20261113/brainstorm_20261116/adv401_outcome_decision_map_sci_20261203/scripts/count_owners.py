#!/usr/bin/env python3
"""Count origin tags (E, P, N) of the 65 main-table cells of the ADV-401 map. Usage: python3 -I count_owners.py <map.md>"""
import re, sys, collections
s = open(sys.argv[1]).read()
a = s.index('## 1.'); side = s.index('Side arms of the same'); c = s.index('## 3.'); d = s.index('## 4.')
names = ['premises', 'rows', 'next', 'surprise', 'time']
cnt = collections.Counter(); bycol = collections.defaultdict(collections.Counter)
n = 0
for block in (s[a:side], s[c:d]):
    for line in block.split('\n'):
        if line.startswith('| **'):
            cols = [x.strip() for x in line.strip().strip('|').split('|')]
            assert len(cols) == 6, line[:60]
            for i, cell in enumerate(cols[1:]):
                t = re.match(r'\[(E|P|N)', cell).group(1)
                cnt[t] += 1; bycol[names[i]][t] += 1; n += 1
print('main cells', n, dict(cnt))
for k in names:
    print(k, dict(bycol[k]))
