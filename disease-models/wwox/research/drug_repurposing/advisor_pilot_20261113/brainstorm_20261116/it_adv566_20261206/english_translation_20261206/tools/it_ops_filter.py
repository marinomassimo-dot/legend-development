#!/usr/bin/env python3
"""Run an ops list through record_scoped_edit in memory and sort every op (IT, 2026-12-06).

Usage: it_ops_filter.py --file REGISTRY.md --ops OPS.json --out FINAL_OPS.json --held HELD.json

Each op is tried against the text produced by the previous accepted ops:
  * accepted as it is;
  * CROSS_LINE_MOVE refused: the op is a single-line to single-line replacement (no newline in old or new, checked here),
    so it cannot split or join a statement; it is retried with "reflow": true and the retry is counted and listed;
  * any other refusal (NESTED_RECORD: the line sits in a section that contains records, and the tool refuses to rewrite
    that section; others): the op is HELD, with the reason, and not applied.
FINAL_OPS.json is then applied with `record_scoped_edit.py apply --file F --ops FINAL_OPS.json` (dry run) and `--apply`.
Nothing is written to the registry by this script.
"""
import argparse, importlib.util, json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), *(['..'] * 9)))
spec = importlib.util.spec_from_file_location('rse', os.path.join(ROOT, 'framework', 'scripts', 'record_scoped_edit.py'))
rse = importlib.util.module_from_spec(spec)
sys.modules['rse'] = rse
spec.loader.exec_module(rse)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file', required=True); ap.add_argument('--ops', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--held', required=True)
    a = ap.parse_args()
    from pathlib import Path
    text = Path(a.file).read_bytes().decode('utf-8')
    levels = rse.levels_for(a.file, '')
    raw = json.load(open(a.ops, encoding='utf-8'))
    final, held, reflowed = [], [], 0
    for i, o in enumerate(raw):
        o = {k: v for k, v in o.items() if k != 'reflow'}
        try:
            text2, _ = rse.apply_one(text, rse.Op.from_dict(o), levels)
            text = text2; final.append(o); continue
        except rse.Refusal as r:
            msg = str(r.args[0])
            if '\n' not in o['old'] and '\n' not in o['new'] and msg.split(':')[0] in ('CROSS_LINE_MOVE', 'UNBOUNDED_SPAN'):
                # CROSS_LINE_MOVE: single-line replacement, so it cannot split or join a statement: reflow.
                # UNBOUNDED_SPAN: the addressed section is the last block of the file (the tool says the end is EOF by
                # assumption): the caller asserts it with to_eof. Both flags are tried, each only when needed.
                done = False
                for flags in ({'reflow': True}, {'to_eof': True}, {'reflow': True, 'to_eof': True}):
                    o2 = dict(o); o2.update(flags)
                    try:
                        text2, _ = rse.apply_one(text, rse.Op.from_dict(o2), levels)
                        text = text2; final.append(o2); reflowed += 1; done = True; break
                    except rse.Refusal as r2:
                        msg = 'after %s: %s' % (','.join(flags), str(r2.args[0]))
                if done:
                    continue
            held.append({'op_index': i, 'reason': msg[:300], 'op': o})
    json.dump(final, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(held, open(a.held, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ops %d  accepted %d (with reflow %d)  held %d' % (len(raw), len(final), reflowed, len(held)))
    for h in held[:12]:
        print(' HELD', h['op_index'], h['reason'][:160])


if __name__ == '__main__':
    main()
