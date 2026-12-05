"""ADV-554: for every card that changed between two Pages builds, print the old and new first block and check what must not change.
usage: compare_cards.py <base pages dir> <new pages dir>   (read-only)"""
import re, sys, html
from pathlib import Path

def cards(root):
    h = Path(root, "index.html").read_text(encoding="utf-8")
    s = h[h.index('<section id="compound-analyses"'):h.index("</section>", h.index('<section id="compound-analyses"'))]
    return {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', s, re.S)}

def parts(a):
    return dict(
        tag=re.search(r'class="ca-tag">(.*?)</span>', a).group(1),
        title=re.search(r"<h4>(.*?)</h4>", a).group(1),
        strand=(re.search(r'class="ca-strand">(.*?)</p>', a) or [None, ""])[1],
        links=re.findall(r'href="([^"]+)"', a),
        facts=re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", a),
        details=(re.search(r"<details>.*?</details>", a, re.S) or [""])[0] if re.search(r"<details>.*?</details>", a, re.S) else "",
    )

INTERNAL = re.compile(r"\b(?:ADV|SCI|IT|HE)[ _-]?\d+\b|SCI_CODEX|\bcodex\b|\bmandate\b|research slot|portfolio reconciliation|repository record \(not included", re.I)
base, new = cards(sys.argv[1]), cards(sys.argv[2])
changed = sorted(k for k in base if k in new and base[k] != new[k])
print("changed:", changed)
for k in changed:
    b, n = parts(base[k]), parts(new[k])
    print("\n==", k)
    print("tag same:", b["tag"] == n["tag"], "| title same:", b["title"] == n["title"], "| strand same:", b["strand"] == n["strand"],
          "| link targets same (order too):", b["links"] == n["links"], "| details block same:", b["details"] == n["details"])
    for label, rows in (("OLD", b["facts"]), ("NEW", n["facts"])):
        for h_, v in rows:
            print(f"  {label} [{h_}] {html.unescape(v)}")
    gained = [v for h_, v in n["facts"] if h_ == "Decision"]
    for v in gained:
        print("  internal-text hit in new Decision:", bool(INTERNAL.search(v)))
    print("  internal-text hit anywhere in new card:", bool(INTERNAL.search(re.sub(r"<[^>]+>", " ", new[k]))))
    ob = {h_: v for h_, v in b["facts"]}; nb = {h_: v for h_, v in n["facts"]}
    print("  boxes added:", sorted(set(nb) - set(ob)), "| removed:", sorted(set(ob) - set(nb)), "| other boxes changed:", sorted(h_ for h_ in ob if h_ in nb and ob[h_] != nb[h_]))
