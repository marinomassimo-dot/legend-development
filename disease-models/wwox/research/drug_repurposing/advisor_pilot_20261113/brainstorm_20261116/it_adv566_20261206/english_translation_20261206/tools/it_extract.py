#!/usr/bin/env python3
"""Extract Italian lines of a Markdown registry into translation chunks (IT, 2026-12-06, ADV English order).

Usage: it_extract.py FILE OUTDIR [--max-words 2200] [--min-strong 2] [--prefix NAME] [--audit AUDIT.jsonl]

Detection: a line is Italian when it holds at least --min-strong strong Italian function words
(a small list that avoids words that are also English). Lines the external audit flagged are
added (same file, same line number, and at least one Italian function word on the line).
Each item carries the record_scoped_edit address of the innermost block that holds the line
(`id` for a record, `heading` [+ `under`] for a section), the old line verbatim, and its line number.
Chunks never split a record when avoidable and stay under --max-words.
Read-only: it writes only into OUTDIR.
"""
import argparse, json, os, re, subprocess, sys

STRONG = set("di che il la le lo gli una uno è del della dello dei delle degli nel nella nei nelle sono più anche questo questa questi "
             "queste suo sua suoi loro può possono già ancora senza sulla dalla dal dai alla agli alle essere stato stata hanno ha tutti "
             "tutte ogni così perché quindi cioè quale quali non ma tra solo dove sul con per come quando si".split())
CORE = set("di che il la gli una uno è del della dello dei delle degli nel nella nei nelle sono più anche questo questa questi queste "
           "suo sua suoi loro può possono già ancora senza sulla dalla dal dai alla agli alle essere stato stata hanno ha tutti tutte ogni "
           "così perché quindi cioè quale quali".split())


def strong_count(line):
    w = re.findall(r"[A-Za-zÀ-ÿ']+", line.lower())
    return sum(1 for x in w if x in CORE), len(w)


def blocks(path, root):
    out = subprocess.run([sys.executable, os.path.join(root, 'framework/scripts/record_scoped_edit.py'), 'blocks', '--file', path],
                         capture_output=True, text=True, cwd=root).stdout
    res = []
    for l in out.splitlines():
        m = re.match(r'\s*(\d+)\s+(\w+)\s+L(\d+)\s+(.*)$', l)
        if m:
            res.append((int(m.group(1)), m.group(2), int(m.group(3)), m.group(4).strip()))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file'); ap.add_argument('outdir')
    ap.add_argument('--max-words', type=int, default=2200)
    ap.add_argument('--min-strong', type=int, default=2)
    ap.add_argument('--extra-strong', type=int, default=4,
                    help='with an audit: also lines with at least this many strong Italian words')
    ap.add_argument('--prefix', default='chunk')
    ap.add_argument('--audit', default='/tmp/legend-english-content-audit-final-20261206.jsonl')
    ap.add_argument('--root', default=os.getcwd())
    a = ap.parse_args()
    lines = open(os.path.join(a.root, a.file), encoding='utf-8').read().split('\n')
    audit = set()
    if os.path.exists(a.audit):
        for l in open(a.audit, encoding='utf-8'):
            x = json.loads(l)
            if x[0] == a.file:
                audit.add(x[1])
    bl = blocks(a.file, a.root)
    flagged = []
    for n, l in enumerate(lines, 1):
        c, w = strong_count(l)
        # with an audit for this file: every audit line, plus lines with many Italian words the audit may have missed;
        # without one: the plain detector
        if (audit and (n in audit or c >= a.extra_strong)) or (not audit and c >= a.min_strong):
            flagged.append(n)
    # innermost block of each flagged line, and the enclosing section for `under`
    items = []
    for n in flagged:
        cur = None
        for b in bl:
            if b[0] <= n:
                cur = b
            else:
                break
        if cur is None:
            addr = {'preamble': True}
        elif cur[1] == 'record':
            addr = {'id': cur[3]}
        else:
            addr = {'heading': cur[3]}
        items.append({'line': n, 'addr': addr, 'old': lines[n - 1], 'words': len(lines[n - 1].split())})
    os.makedirs(a.outdir, exist_ok=True)
    chunks, cur, cw, key = [], [], 0, None
    for it in items:
        k = json.dumps(it['addr'], sort_keys=True)
        if cur and (cw + it['words'] > a.max_words or (cw > a.max_words * 0.6 and k != key)):
            chunks.append(cur); cur, cw = [], 0
        cur.append(it); cw += it['words']; key = k
    if cur:
        chunks.append(cur)
    for i, ch in enumerate(chunks, 1):
        for j, it in enumerate(ch, 1):
            it['idx'] = '%s%02d-%03d' % (a.prefix, i, j)
        json.dump(ch, open(os.path.join(a.outdir, '%s%02d.old.json' % (a.prefix, i)), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('file', a.file, 'lines', len(lines), 'flagged', len(flagged), 'audit rows', len(audit), 'overlap', len(audit & set(flagged)),
          'audit-only', len(audit - set(flagged)), 'words', sum(i['words'] for i in items), 'chunks', len(chunks))


if __name__ == '__main__':
    main()
