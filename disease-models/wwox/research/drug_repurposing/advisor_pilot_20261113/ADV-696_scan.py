#!/usr/bin/env python3
"""ADV-696: does a value that was corrected today still stand uncorrected in any file written or changed today?
Population: every .md/.json/.tsv/.txt/.py/.jsonl/.csv/.ack file under /home/desktop/legend-development newer than 2026-12-19 00:00 local,
all worktrees included, except files/fulltext, files/supplement, .git, _external_repos, node_modules, __pycache__ and ~/.claude/projects;
this scan's own ADV-696_* files are excluded; identical content (same SHA-256) is counted once and its copies are listed. Prints pattern, file name, line number and copy count only (no text).
Patterns: superseded values (tail 0.25 / exp(-Q/2)*(1+Q/2) / 'one common effect'; group size 8 for the two acetyl-SPM conditions; SEM 2.75) and, for contrast, the corrected values (Q 6.35, tail 0.0675/0.068).
Usage: python3 -I ADV-696_scan.py   (about 30 s)"""
import os, re, hashlib, collections, subprocess
ROOT = '/home/desktop/legend-development'
out = subprocess.run(['find', '.', '(', '-path', './files/fulltext', '-o', '-path', './files/supplement', '-o', '-path', '*/.git', '-o', '-path', './_external_repos', '-o', '-path', '*/node_modules', '-o', '-path', '*/__pycache__', ')', '-prune', '-o', '-type', 'f', '-newermt', '2026-12-19 00:00',
                      '(', '-name', '*.md', '-o', '-name', '*.json', '-o', '-name', '*.tsv', '-o', '-name', '*.txt', '-o', '-name', '*.py', '-o', '-name', '*.jsonl', '-o', '-name', '*.ack', '-o', '-name', '*.csv', ')', '-print'],
                     cwd=ROOT, capture_output=True, text=True).stdout.split('\n')
files = [f for f in out if f and not os.path.basename(f).startswith('ADV-696_')]   # the scan's own files hold the patterns (the ADV-687 lesson: a detector's corpus must not contain the detector)
P = collections.OrderedDict([
 ('S1 tail 0.25 or 4-df formula', re.compile(r'(p|tail|P)\s*[≈~=]\s*0?\.25\b|0\.249\b|exp\(-Q/2\)\s*[·*]\s*\(1|\(1\s*\+\s*Q/2\)')),
 ('S2 "one common effect"', re.compile(r'(not|in)distinguishable from (one|a) common|one common effect', re.I)),
 ('S3 acetyl-SPM group size 8', re.compile(r'(acetyl[- ]?spermine|AcSpm|N1-acetyl-SPM|Nacetyl SPM|SPM).{0,120}(\bn\s*=\s*8\b|Number\s*=\s*8|\beight\b)|(\bn\s*=\s*8\b|Number\s*=\s*8).{0,120}(AcSpm|acetyl-SPM|SPM)', re.I)),
 ('S4 SEM 2.75', re.compile(r'(±|SEM|SE).{0,20}\b2\.75\b|\b2\.75\b.{0,20}(SEM|±)')),
 ('C1 raw-difference Q 5.39', re.compile(r'\bQ\s*[=≈]\s*5\.39|5\.3908')),
 ('C2 corrected tail 0.0675/0.068', re.compile(r'0\.0675|0\.06751|\b0\.068\b')),
 ('C3 log-ratio Q 6.35', re.compile(r'\bQ\s*[=≈]\s*6\.35|\b6\.35\b')),
])
seen = {}; hits = collections.defaultdict(list)
for f in files:
    try: b = open(os.path.join(ROOT, f[2:]), 'rb').read()
    except OSError: continue
    h = hashlib.sha256(b).hexdigest()
    if h in seen: seen[h].append(f); continue
    seen[h] = [f]
    for ln, l in enumerate(b.decode('utf-8', 'ignore').split('\n'), 1):
        for k, r in P.items():
            if r.search(l): hits[(k, f)].append(ln)
print('files changed today (text types):', len(files), '; unique contents:', len(seen))
for (k, f), lns in sorted(hits.items()):
    print('%-34s %-3d line(s) %-22s %s (copies: %d)' % (k, len(lns), ','.join(map(str, lns[:6])), f[2:], len(seen[hashlib.sha256(open(os.path.join(ROOT, f[2:]), 'rb').read()).hexdigest()])))
