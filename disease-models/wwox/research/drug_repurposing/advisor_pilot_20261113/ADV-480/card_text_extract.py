import re, sys, html as H
from pathlib import Path
t = Path(sys.argv[1], "index.html").read_text(encoding="utf-8")
s = t[t.index('<section id="compound-analyses"'):]
s = s[:s.index("</section>")+10]
cards = {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', s, re.S)}
print(len(cards), sorted(cards))
for k in sys.argv[3:]:
    c = cards[k]
    Path(f"{sys.argv[2]}/{k}.raw.html").write_text(c)
    c2 = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', c, flags=re.S)
    c2 = re.sub(r'</?(p|li|ul|ol|div|h\d|section|article|details|summary|tr|table|dt|dd|br)[^>]*>', '\n', c2)
    c2 = re.sub(r'<[^>]+>', '', c2)
    c2 = H.unescape(c2)
    c2 = re.sub(r'\n\s*\n+', '\n', c2)
    Path(f"{sys.argv[2]}/{k}.txt").write_text(c2)
    print(k, len(c), len(c2))
