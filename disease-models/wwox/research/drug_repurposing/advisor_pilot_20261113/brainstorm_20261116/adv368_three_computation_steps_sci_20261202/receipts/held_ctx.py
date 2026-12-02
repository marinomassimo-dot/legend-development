import os, re, sys
root = "/home/desktop/legend-development/files"
want = sys.argv[1:]
found = {}
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f in want and f not in found:
            found[f] = os.path.join(dp, f)
for f in want:
    p = found.get(f)
    if not p:
        print("NOT FOUND", f); continue
    t = open(p, errors="ignore").read()
    if f.endswith((".xml", ".html")):
        t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t)
    print("=====", f, len(t), p.replace(root, "files"))
    hits = [m.start() for m in re.finditer(r"WWOX|Wwox|WOX1", t)]
    shown = 0; last = -10**9
    for h in hits:
        win = t[max(0, h - 350): h + 350]
        if re.search(r"mitochond", win, re.I) and h - last > 700:
            print("  ...", win, "...\n"); shown += 1; last = h
            if shown >= 2: break
    if not shown: print("  (no WWOX within 350 chars of 'mitochond'); WWOX hits:", len(hits))
