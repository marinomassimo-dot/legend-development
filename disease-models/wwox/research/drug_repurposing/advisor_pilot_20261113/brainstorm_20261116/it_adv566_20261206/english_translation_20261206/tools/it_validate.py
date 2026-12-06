#!/usr/bin/env python3
"""Check a translated chunk against its Italian original and emit record-scoped ops (IT, 2026-12-06).

Usage: it_validate.py CHUNK.old.json CHUNK.new.json OPS_OUT.json [--report REPORT.md]

CHUNK.new.json is a list of {"idx": ..., "new": ...}. Every item of the old file must appear once.
A translated line passes only when ALL of these hold; otherwise it is reported and NOT written to the ops file:
  * the multiset of protected tokens is identical: URLs, wikilinks [[..]], backticked spans, numbers (a decimal comma
    is read as a decimal point), ALL-CAPS tokens of 4+ letters or with an underscore (controlled labels such as DATO,
    INFERENZA, IPOTESI, REVIVAL_TRIGGER), non-ASCII symbols/emoji, and the counts of '**', '|', '[[', '(' and ')';
  * the line keeps its leading '**Field:**' key unchanged;
  * residual Italian: at most 1 strong Italian function word;
  * length ratio new/old within 0.5..1.8;
  * a line that is unchanged is a no-op (already English) and is dropped from the ops without complaint.
It never edits a registry; `record_scoped_edit.py apply --ops` does that, after a dry run.
"""
import argparse, collections, json, re, sys

CORE = set("di che il la gli una uno è del della dello dei delle degli nel nella nei nelle sono più anche questo questa questi queste "
           "suo sua suoi loro può possono già ancora senza sulla dalla dal dai alla agli alle essere stato stata hanno ha tutti tutte ogni "
           "così perché quindi cioè quale quali".split())
URL = re.compile(r'https?://\S+')
WIKI = re.compile(r'\[\[[^\]]*\]\]')
BT = re.compile(r'`[^`]*`')
NUM = re.compile(r'\d+(?:[.,]\d+)*')
CAPS = re.compile(r'\b(?:[A-Z][A-Z0-9]{3,}|[A-Z0-9]+_[A-Z0-9_]+)\b')
SYM = re.compile(r'[^\x00-ÿ‐-―‘-”…−]')  # emoji and symbols, not Latin-1 letters or common punctuation


def tokens(s):
    t = collections.Counter()
    for u in URL.findall(s):
        t['url:' + u.rstrip('.,;)')] += 1
    for w in WIKI.findall(s):
        t['wiki:' + w] += 1
    for b in BT.findall(s):
        t['bt:' + b] += 1
    rest = BT.sub(' ', WIKI.sub(' ', URL.sub(' ', s)))
    for n in NUM.findall(rest):
        t['num:' + n.replace(',', '.').rstrip('.')] += 1
    for c in CAPS.findall(rest):
        t['caps:' + c] += 1
    for y in SYM.findall(s):
        t['sym:' + y] += 1
    for k in ('**', '|', '[[', '(', ')'):
        t['cnt:' + k] = s.count(k)
    return t


def italian(s):
    w = re.findall(r"[A-Za-zÀ-ÿ']+", s.lower())
    return sum(1 for x in w if x in CORE)


def key_of(s):
    m = re.match(r'(\s*(?:[-*]\s+)?\*\*[^*]{1,60}?\*\*)', s)
    return m.group(1) if m else ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('old'); ap.add_argument('new'); ap.add_argument('ops'); ap.add_argument('--report')
    a = ap.parse_args()
    old = json.load(open(a.old, encoding='utf-8'))
    new = {x['idx']: x['new'] for x in json.load(open(a.new, encoding='utf-8'))}
    ops, bad, same = [], [], 0
    extra = set(new) - {o['idx'] for o in old}
    for o in old:
        n = new.get(o['idx'])
        if n is None:
            bad.append((o['idx'], 'MISSING')); continue
        if n == o['old']:
            same += 1; continue
        why = []
        to, tn = tokens(o['old']), tokens(n)
        if to != tn:
            d1 = to - tn; d2 = tn - to
            why.append('TOKENS lost %s added %s' % (dict(d1), dict(d2)))
        if key_of(o['old']) != key_of(n):
            why.append('KEY %r -> %r' % (key_of(o['old']), key_of(n)))
        if italian(n) > 1:
            why.append('RESIDUAL_ITALIAN %d' % italian(n))
        r = len(n) / max(1, len(o['old']))
        if not (0.5 <= r <= 1.8):
            why.append('LENGTH_RATIO %.2f' % r)
        if '\n' in n:
            why.append('NEWLINE_IN_LINE')
        if why:
            bad.append((o['idx'], '; '.join(why)))
            continue
        op = {'op': 'replace-within', 'old': o['old'], 'new': n}
        op.update(o['addr'])
        ops.append(op)
    json.dump(ops, open(a.ops, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    rep = ['items %d  pass %d  unchanged %d  rejected %d  extra-ids %d' % (len(old), len(ops), same, len(bad), len(extra))]
    for i, w in bad:
        rep.append('REJECT %s: %s' % (i, w[:700]))
    for i in sorted(extra):
        rep.append('EXTRA %s' % i)
    txt = '\n'.join(rep)
    print(txt)
    if a.report:
        open(a.report, 'w', encoding='utf-8').write(txt + '\n')
    sys.exit(1 if bad or extra else 0)


if __name__ == '__main__':
    main()
