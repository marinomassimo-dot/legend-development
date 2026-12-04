import subprocess, re, sys
W = '/home/desktop/legend-development/.claude/worktrees/adv464-dashboard-integration'
def g(*a):
    return subprocess.run(['git', '-C', W, *a], capture_output=True, text=True).stdout.strip()
refs = g('for-each-ref', '--format=%(refname:short)', 'refs/heads/codex', 'refs/remotes').split()
refs = [r for r in refs if r.startswith('codex/') or '/codex' in r]
DOS = re.compile(r'^disease-models/wwox/research/drug_repurposing/continuous_compounds/([a-z0-9_]+)/README\.md$')
rows = []
for r in refs:
    ahead = int(g('rev-list', '--count', 'development/main..' + r) or 0)
    if not ahead:
        continue
    last = g('log', '-1', '--format=%cd', '--date=format:%Y-%m-%d %H:%M', r)
    files = g('diff', '--name-only', 'development/main...' + r).splitlines()
    dos = sorted({m.group(1) for f in files for m in [DOS.match(f)] if m})
    rows.append((last, r, ahead, dos))
rows.sort()
for last, r, ahead, dos in rows:
    print(f'{last}\t{r}\tahead={ahead}\tdossiers={",".join(dos)}')
