import sys, re, hashlib
from pathlib import Path
root = sys.argv[1]
h = Path(root, "index.html").read_text(encoding="utf-8")
s = h.index('<section id="compound-analyses"')
e = h.index("</section>", s) + 10
sec = h[s:e]
cards = {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}
print("section sha256", hashlib.sha256(sec.encode()).hexdigest(), "bytes", len(sec.encode()), "cards", len(cards))
print([k for k in cards if re.search("diran|fenflu|pridop", k)])
for k in cards:
    if re.search("diran|fenflu|pridop", k):
        Path(sys.argv[2], "card_%s.html" % k).write_text(cards[k])
