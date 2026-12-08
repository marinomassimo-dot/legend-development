#!/usr/bin/env python3
"""ADV-598 census builder (stdlib only). Run from the repository root: python3 -I <this file>.

1. Lists files ADDED under disease-models/wwox/research/drug_repurposing/ between 2026-12-01 and
   2026-12-08 whose name is RESULT*.md (set A, the assigned perimeter) or ADV-NNN_result.md /
   ATLAS_EVAL_RESULT_20261207.md (set B, added by this census because the pages work is otherwise
   invisible to part (c)).
2. Takes, verbatim, the first bold span after the headline heading as the result sentence.
3. Finds consumers: files outside the result's own folder that cite its id, by tier.
Classification (class, subject) is a judgement and lives in CLASSIFY below, written by hand."""
import json, os, re, subprocess, sys, collections

BASE = 'disease-models/wwox/research/drug_repurposing/'
OUT = BASE + 'advisor_pilot_20261113/week_census_20261208_sci/'

def sh(args):
    return subprocess.run(args, capture_output=True, text=True).stdout

log = sh(['git', 'log', '--since=2026-12-01T00:00:00', '--until=2026-12-09T00:00:00', '--diff-filter=A',
          '--no-renames', '--name-only', '--date=short', '--format=@@%h|%ad|%s', '--', BASE])
rows, cur = [], None
for line in log.splitlines():
    if line.startswith('@@'):
        h, d, s = line[2:].split('|', 2); cur = (h, d, s)
    elif line.strip() and cur:
        n = os.path.basename(line)
        st = 'A' if (n.startswith('RESULT') and n.endswith('.md')) else (
            'B' if (re.match(r'ADV-\d+_result\.md$', n) or n == 'ATLAS_EVAL_RESULT_20261207.md') else None)
        if st:
            rows.append(dict(path=line.strip(), set=st, commit=cur[0], date=cur[1], subj=cur[2]))
rows.sort(key=lambda r: (r['set'], r['date'], r['path']))
for i, r in enumerate(rows, 1):
    r['n'] = i

KEY = re.compile(r'^#{1,4}\s.*(headline|bottom line|short answer|answer|outcome|verdict|result|summary|finding|what changed|conclusion|decision)', re.I)
INL = re.compile(r'^\**(headline|bottom line|short answer|answer|outcome|verdict|result|summary|conclusion|plain answer)\b', re.I)

def head(path):
    lines = open(path, encoding='utf-8', errors='replace').read().splitlines()
    title = next((l for l in lines if l.startswith('#')), lines[0] if lines else '').lstrip('# ').strip()
    start = 0
    for i, l in enumerate(lines[1:], 1):
        if KEY.match(l) or INL.match(l):
            start = i; break
    chunk = '\n'.join(lines[start:start + 40])
    m = re.search(r'\*\*([^*]{50,500}?)\*\*', chunk)
    sent = re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''
    ok = bool(sent) and sent[0].isalnum() or sent[:1] in '"(`'
    if not (sent and ok and len(sent) >= 40):
        sent = ''
    return title, sent

def token(path):
    m = re.search(r'RESULT_ADV(\d+)', path) or re.search(r'ADV-(\d+)_result', path)
    if m: return 'ADV-' + m.group(1), 'ADV' + m.group(1)
    for part in path.split('/'):
        m = re.match(r'adv(\d+)_', part) or re.match(r'ADV-(\d+)$', part)
        if m: return 'ADV-' + m.group(1), 'ADV' + m.group(1)
    for part in path.replace(BASE, '').split('/')[:-1][::-1]:
        if part not in ('advisor_pilot_20261113', 'brainstorm_20261116'):
            return part, part
    return os.path.basename(path), os.path.basename(path)

def tier(f):
    if f.endswith('research_portfolio.tsv'): return 'portfolio'
    if '/registries/' in f or 'dismissal_ledger' in f or 'hypothesis_packages' in f: return 'registry'
    if '/continuous_compounds/' in f or '/view/' in f or 'compound_card' in f or 'cards' in f.split('/')[-1]: return 'card'
    if f.endswith('assignments.jsonl') or '/assignments/' in f: return 'assign'
    return 'later'

cache = {}
for r in rows:
    r['title'], r['sent'] = head(r['path'])
    tok, key = token(r['path'])
    r['tok'] = tok
    parent = os.path.dirname(r['path'])
    own_dirs = [parent]
    if re.search(r'/delegate|/mine/', r['path']):
        own_dirs.append(os.path.dirname(parent))
    r['child'] = bool(re.search(r'BLIND_(RECOMPUTE|VERIFY)|RESULT_READ|/delegate|/mine/', r['path']))
    if tok not in cache:
        hits = sh(['git', 'grep', '-l', '-F', tok, '--', 'disease-models', 'framework', 'governance', 'roles', 'files']).split()
        cache[tok] = hits
    top_level = parent.endswith('advisor_pilot_20261113')
    cons = collections.defaultdict(list)
    for f in cache[tok]:
        if top_level and (f == r['path'] or f.endswith('assignments/%s.md' % tok)): continue
        if not top_level and any(f.startswith(d + '/') or f == d for d in own_dirs): continue
        if f.endswith('assignments/%s.md' % tok): continue
        if f.startswith(OUT): continue
        # a result mentioned only inside its own sibling result series (same ADV number) is not a consumer
        if re.search(re.escape(tok.replace('ADV-', 'ADV-')) + r'[A-Z]?[_/]', f) and tok.startswith('ADV-') and ('%s_' % tok in f or ('/adv%s_' % tok[4:]) in f): continue
        cons[tier(f)].append(f)
    r['cons'] = {k: len(v) for k, v in cons.items()}
    r['cons_ex'] = {k: [x.replace(BASE, '') for x in v[:2]] for k, v in cons.items()}
    c = r['cons']
    r['consumed'] = ('STATE' if (c.get('portfolio') or c.get('registry') or c.get('card')) else
                     'FOLLOW' if (c.get('later') or c.get('assign')) else 'NONE')

json.dump(rows, open(os.environ.get('CENSUS_JSON', '/dev/null'), 'w'), indent=1) if os.environ.get('CENSUS_JSON') else None

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'dump':
    for r in rows:
        print(r['n'], r['tok'], r['consumed'], r['cons'], '|', r['sent'][:60])
