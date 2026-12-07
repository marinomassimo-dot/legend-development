"""Apply the heading translation map: heading lines in the five state files, then every '#<old heading>' reference in the repo.
Usage: headapply.py check|apply"""
import json, os, re, sys, subprocess
R = '/home/desktop/legend-development/.claude/worktrees/it47-g01-it52q01-20261206/'
W = R + 'disease-models/wwox/'
T = '/home/desktop/.claude/jobs/0dc581ca/tmp/'
mode = sys.argv[1]
heads = json.load(open(T + 'italian_headings.json', encoding='utf-8'))
en = json.load(open(T + 'headings_en.json', encoding='utf-8'))
pairs = {}
bad = []
for f, i, l in heads:
    n = en.get(l)
    if n is None:
        bad.append(('MISSING', l)); continue
    if n == l:
        continue
    # invariants
    if re.match(r'^(#+) ', n).group(1) != re.match(r'^(#+) ', l).group(1):
        bad.append(('LEVEL', l)); continue
    if n.count('[[') != l.count('[[') or n.count(']]') != l.count(']]'):
        bad.append(('WIKI', l)); continue
    for pat in (r'`[^`]*`', r'\d+(?:[.,]\d+)?', r'(?:DL|HYP|FT|PAPER|CLAIM|CORPUS|MOL|BIO|MECH|METH|META)[-\s][A-Z0-9-]+'):
        f1 = [x.replace(',', '.') for x in re.findall(pat, l)]
        f2 = [x.replace(',', '.') for x in re.findall(pat, n)]
        if f1 != f2:
            bad.append(('TOKENS ' + pat[:12], l + '  ==>  ' + n)); break
    else:
        pairs[(f, l)] = n
print('pairs', len(pairs), 'problems', len(bad))
for b in bad[:40]:
    print(b[0], b[1][:200])
if mode == 'check':
    sys.exit(0)
if bad:
    print('refusing to apply with problems'); sys.exit(2)
# 1. heading lines
bytefile = {}
changed_heads = 0
for f in sorted({k[0] for k in pairs}):
    p = W + f
    lines = open(p, encoding='utf-8').read().split('\n')
    mp = {k[1]: v for k, v in pairs.items() if k[0] == f}
    for idx, l in enumerate(lines):
        if l in mp:
            lines[idx] = mp[l]; changed_heads += 1
    open(p, 'w', encoding='utf-8').write('\n'.join(lines))
print('heading lines changed', changed_heads)
# 2. references
reps = sorted({('#' + re.sub(r'^#+ ', '', k[1]), '#' + re.sub(r'^#+ ', '', v)) for k, v in pairs.items()}, key=lambda x: -len(x[0]))
refs = 0
for dp, dn, fn in os.walk(R):
    if '/.git' in dp:
        continue
    for x in fn:
        if not x.endswith(('.md', '.json', '.jsonl', '.tsv', '.txt')):
            continue
        p = os.path.join(dp, x)
        if '/tr' in p and 'english_translation' in p and x.endswith('.json'):
            continue
        try:
            s = open(p, encoding='utf-8').read()
        except Exception:
            continue
        if '#' not in s:
            continue
        s2 = s
        for o, n in reps:
            if o in s2:
                refs += s2.count(o)
                s2 = s2.replace(o, n)
        if s2 != s:
            open(p, 'w', encoding='utf-8').write(s2)
            print('refs updated in', p.replace(R, ''))
print('reference occurrences replaced', refs)
