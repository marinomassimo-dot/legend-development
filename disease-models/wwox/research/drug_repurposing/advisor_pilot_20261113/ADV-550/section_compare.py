import re, html, sys, json
from pathlib import Path
base, new, out = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
mask = lambda s: re.sub(r"\d", "#", s)

def cards(root):
    h = (root / "index.html").read_text(encoding="utf-8")
    s = h.index('<section id="compound-analyses"')
    e = h.index("</section>", s) + len("</section>")
    return {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', h[s:e], re.S)}

def parts(c):
    t = lambda x: html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x))).strip()
    d = dict(re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", c))
    det = c.partition("<details>")[2]
    return dict(found=t(d.get("What the analysis found", d.get("Why it matters", ""))), forward=t(d.get("What would move it forward", "")),
                detail=t(det.partition("<ul>")[0].replace("Evidence and scientific detail", "")), whole=t(c))

sent = lambda s: [x for x in re.split(r"(?<=[.!?])\s+(?=[A-Z])", s) if x]
B, N = cards(base), cards(new)
rows = []
for k in sorted(set(B) | set(N)):
    if B.get(k) == N.get(k):
        continue
    b, n = parts(B[k]), parts(N[k])
    bs = sent(b["found"] + " " + b["forward"] + " " + b["detail"])
    ns = sent(n["found"] + " " + n["forward"] + " " + n["detail"])
    rows.append(dict(slug=k, old_found=mask(b["found"]), new_found=mask(n["found"]), old_forward=mask(b["forward"]), new_forward=mask(n["forward"]),
                     old_detail=mask(b["detail"]), new_detail=mask(n["detail"]),
                     chars_old=len(b["whole"]), chars_new=len(n["whole"]),
                     gained=[mask(x) for x in ns if x not in bs], lost=[mask(x) for x in bs if x not in ns],
                     reopen_printed_old=sum(x.startswith("Reopen") for x in bs), reopen_printed_new=sum(x.startswith("Reopen") for x in ns)))
json.dump(rows, open(out, "w"), indent=1, ensure_ascii=False)
for r in rows:
    print(r["slug"], "| chars", r["chars_old"], "->", r["chars_new"], "| gained", len(r["gained"]), "lost", len(r["lost"]), "| detail old/new", len(r["old_detail"]), len(r["new_detail"]),
          "| Reopen sentences printed old/new", r["reopen_printed_old"], r["reopen_printed_new"])
