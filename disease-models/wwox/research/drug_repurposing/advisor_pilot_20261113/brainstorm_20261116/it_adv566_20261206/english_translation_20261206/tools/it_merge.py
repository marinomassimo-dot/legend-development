#!/usr/bin/env python3
"""Merge side proposals into a chunk's new.json, re-validate, and write the ops file (IT, 2026-12-06).

Usage: it_merge.py FOLDER CHUNK [CHUNK ...]      (CHUNK is a prefix such as d03; files FOLDER/CHUNK.old.json, .new.json)

Translators hold lines back in side files (CHUNK.proposed.json, .proposed_rejected.json, .held.json, .alt.json,
.proposed_caps.json), each either a list of {idx, new|proposed|proposed_text} or a dict {idx: text}. A proposal replaces
the held line only when it passes it_validate.check_line. CHUNK.new.json is backed up once to CHUNK.new.orig.json.
Then the chunk is validated and CHUNK.ops.json and CHUNK.report.txt are rewritten.
"""
import glob, importlib.util, json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('itv', os.path.join(HERE, 'it_validate.py'))
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
SIDE = ('proposed', 'proposed_rejected', 'held', 'alt', 'proposed_caps')


def side_props(folder, ch):
    props = {}
    for kind in SIDE:
        f = os.path.join(folder, '%s.%s.json' % (ch, kind))
        if not os.path.exists(f):
            continue
        try:
            d = json.load(open(f, encoding='utf-8'))
        except Exception:
            continue
        if isinstance(d, dict):
            for k, t in d.items():
                if isinstance(t, str):
                    props[k] = t
        elif isinstance(d, list):
            for x in d:
                if isinstance(x, dict) and 'idx' in x:
                    t = x.get('new') or x.get('proposed') or x.get('proposed_text')
                    if isinstance(t, str):
                        props[x['idx']] = t
    return props


def main():
    folder = sys.argv[1]
    for ch in sys.argv[2:]:
        oldf = os.path.join(folder, ch + '.old.json')
        newf = os.path.join(folder, ch + '.new.json')
        bak = os.path.join(folder, ch + '.new.orig.json')
        if not os.path.exists(bak):
            shutil.copy(newf, bak)
        old = {x['idx']: x['old'] for x in json.load(open(oldf, encoding='utf-8'))}
        new = json.load(open(bak, encoding='utf-8'))
        props = side_props(folder, ch)
        took = 0
        for x in new:
            i = x['idx']
            if x['new'] == old[i] and i in props and props[i] != old[i]:
                if not old[i].lstrip().startswith('#') and not v.check_line(old[i], props[i]):
                    x['new'] = props[i]
                    took += 1
        json.dump(new, open(newf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        r = subprocess.run([sys.executable, os.path.join(HERE, 'it_validate.py'), oldf, newf,
                            os.path.join(folder, ch + '.ops.json'), '--report', os.path.join(folder, ch + '.report.txt')],
                           capture_output=True, text=True)
        print(ch, 'side-proposals taken', took, '|', r.stdout.splitlines()[0] if r.stdout else r.stderr[:200])


if __name__ == '__main__':
    main()
