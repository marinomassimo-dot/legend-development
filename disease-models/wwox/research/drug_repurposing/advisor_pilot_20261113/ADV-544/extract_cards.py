import sys, re, hashlib, json
from pathlib import Path
root, out = sys.argv[1], sys.argv[2]
html = Path(root, "index.html").read_text(encoding="utf-8")
start = html.index('<section id="compound-analyses"')
end = html.index("</section>", start) + len("</section>")
sec = html[start:end]
print("section sha256", hashlib.sha256(sec.encode()).hexdigest(), len(sec.encode()))
cards = {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}
print("cards", len(cards))
rows = []
for k, c in cards.items():
    pm = set(re.findall(r'pubmed\.ncbi\.nlm\.nih\.gov/(\d+)', c)) | set(re.findall(r'PMID[:\s]*(\d{6,9})', c))
    txt = re.sub(r'<[^>]+>', ' ', c)
    txt = re.sub(r'\s+', ' ', txt)
    rows.append((k, len(pm), len(txt.split())))
    Path(out, k + ".html").write_text(c, encoding="utf-8")
    Path(out, k + ".txt").write_text(txt, encoding="utf-8")
rows.sort(key=lambda r: -r[1])
json.dump(rows, open(Path(out, "_rows.json"), "w"))
for r in rows[:60]:
    print(*r)
