"""ADV-544: words per card, first block (Decision + found/why + forward blocks before the details), found paragraph, detail block, from the per-card html. usage: length_stats.py <cards dir> slug..."""
import re, sys, html
from pathlib import Path
d = Path(sys.argv[1])
def w(x): return len(re.sub(r"<[^>]+>", " ", html.unescape(x)).split())
for s in sys.argv[2:]:
    h = (d / (s + ".html")).read_text(encoding="utf-8")
    det = re.search(r"<details>(.*?)</details>", h, re.S)
    dh = det.group(1) if det else ""
    head = h.replace(det.group(0), "") if det else h
    dl = dict(re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", head, re.S))
    f = dl.get("What the analysis found", "")
    fp = re.sub(r"<[^>]+>", "", html.unescape(f))
    print(f"{s}: card {w(h)} words; first block {sum(w(v)+w(k) for k,v in dl.items())}; found paragraph {w(f)} words / {len(fp.strip())} chars; detail {w(dh)}; blocks {list(dl)}")
