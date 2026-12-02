import os, re, glob, json
root = "/home/desktop/legend-development/files"
pat_w = re.compile(r"wwox|wox1", re.I)
pat_m = re.compile(r"mitochond", re.I)
pat_p = re.compile(r"proteom|mass spectrom|MS/MS|LC-MS", re.I)
rows = []
n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.lower().endswith((".xml", ".md", ".txt", ".html", ".json")):
            continue
        p = os.path.join(dp, f)
        try:
            if os.path.getsize(p) > 30_000_000: continue
            t = open(p, "r", errors="ignore").read()
        except Exception:
            continue
        n += 1
        w = len(pat_w.findall(t)); m = len(pat_m.findall(t)); pr = len(pat_p.findall(t))
        if w and m:
            rows.append((f, w, m, pr, len(t)))
print("files scanned", n, "| files with WWOX and mitochond:", len(rows))
rows.sort(key=lambda r: -r[2])
json.dump(rows, open("/home/desktop/.claude/jobs/e79ea6a5/tmp/data/held_scan.json", "w"))
for r in rows[:45]:
    print(r)
