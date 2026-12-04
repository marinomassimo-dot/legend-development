import sys, re, hashlib, json
from pathlib import Path

def section(root):
    html = Path(root, "index.html").read_text(encoding="utf-8")
    start = html.index('<section id="compound-analyses"')
    end = html.index("</section>", start) + len("</section>")
    return html[start:end]

def cards(sec):
    return {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}

res = {}
for name, root in (("base", sys.argv[1]), ("new", sys.argv[2])):
    s = section(root)
    c = cards(s)
    res[name] = dict(sha256=hashlib.sha256(s.encode()).hexdigest(), bytes=len(s.encode()), cards=len(c), ids=c)
b, n = res["base"], res["new"]
added = sorted(set(n["ids"]) - set(b["ids"]))
removed = sorted(set(b["ids"]) - set(n["ids"]))
changed = sorted(k for k in set(b["ids"]) & set(n["ids"]) if b["ids"][k] != n["ids"][k])
print("base", b["cards"], b["sha256"], b["bytes"])
print("new ", n["cards"], n["sha256"], n["bytes"])
print("added", added)
print("removed", removed)
print("changed", changed)
for k in ("amlexanox", "btx_a51"):
    print(k, "in new section:", k in n["ids"], "| in base:", k in b["ids"])
for k in added:
    print("--", k, re.sub(r"<[^>]+>", " ", n["ids"][k])[:400])
