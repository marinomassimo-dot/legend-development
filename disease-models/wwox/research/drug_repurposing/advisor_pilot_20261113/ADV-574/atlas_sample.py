"""ADV-574: size the atlas surface (<pages>/atlante). Prints, per top-level section, occurrences and distinct sentences-windows,
then a fixed-seed random sample of distinct windows (masked) for hand classification. usage: atlas_sample.py <atlas dir> [n]"""
import collections
import random
import sys

import variant_scan as v

occurrences, windows, files = collections.Counter(), collections.defaultdict(set), collections.Counter()
first = {}
for f, rel in v.files_of([sys.argv[1]], set()):
    raw = v.read(f)
    if raw is None:
        continue
    text = v.normalise(raw, f.suffix)
    hits = v.scan(text)
    if not hits:
        continue
    section = rel.split("/")[0] if "/" in rel else "(top-level files)"
    files[section] += 1
    for s, e, kind in hits:
        occurrences[section] += 1
        key = (kind, text[max(0, s - 50): e + 30])
        windows[section].add(key)
        first.setdefault(key, (rel, text[max(0, s - 140): s] + "[[" + text[s:e] + "]]" + text[e: e + 90]))
for section in sorted(occurrences, key=occurrences.get, reverse=True):
    print(f"{section}\tfiles_with_hits={files[section]}\toccurrences={occurrences[section]}\tdistinct_windows={len(windows[section])}")
print(f"ALL\toccurrences={sum(occurrences.values())}\tdistinct_windows={len(first)}")
random.seed(574)
for i, key in enumerate(random.sample(sorted(first), int(sys.argv[2]) if len(sys.argv) > 2 else 0), 1):
    rel, ctx = first[key]
    print(f"S{i:02d}\t{key[0]}\t{rel}\t{v.mask(ctx)}")
