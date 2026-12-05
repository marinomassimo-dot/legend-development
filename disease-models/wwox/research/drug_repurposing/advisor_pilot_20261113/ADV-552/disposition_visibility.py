"""ADV-552: for every Targeted-comparison card (no Decision box by design), does the visible card text state a disposition (priority / parked / deferred / not advanced)?
usage: disposition_visibility.py <cards dir> <continuous_compounds/README.md>   Counts and slugs only."""
import re, sys, glob, os, html
cards, reg = sys.argv[1], open(sys.argv[2], encoding="utf-8").read()
labels = {}
for line in reg.splitlines():
    m = re.match(r"\*\*(.+?)\*\*", line)
    if m:
        labels[re.sub(r"[^a-z0-9]+", " ", m.group(1).lower())] = m.group(1)
out = {"with": [], "without": [], "silent": []}
for f in sorted(glob.glob(cards + "/*.html")):
    h = open(f, encoding="utf-8").read()
    if "Targeted comparison" not in h.split('class="ca-tag">')[1][:60]:
        continue
    txt = html.unescape(re.sub(r"<[^>]+>", " ", h)).lower()
    slug = os.path.basename(f)[:-5]
    visible = bool(re.search(r"priority|parked|deferred|defer |not advanced|park ", txt))
    title = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h4>(.*?)</h4>", h, re.S).group(1))).lower()
    key = re.sub(r"[^a-z0-9]+", " ", title).strip()
    cands = [v for k, v in labels.items() if k.startswith(key + " ") or k == key]
    lab = next((v for v in cands if re.search(r"park|defer", v.lower())), cands[0] if cands else "")
    parked = bool(re.search(r"park|defer", lab.lower()))
    (out["with"] if visible else out["without"]).append(slug)
    if parked and not visible:
        out["silent"].append(slug)
print("Targeted comparison cards:", len(out["with"]) + len(out["without"]))
print("visible disposition words (priority/parked/deferred/not advanced):", len(out["with"]))
print("none:", len(out["without"]))
print("register label says parked/deferred but the card is silent:", len(out["silent"]), out["silent"])
