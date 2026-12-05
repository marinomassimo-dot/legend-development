import sys, re, html
from pathlib import Path
b, n = sys.argv[1], sys.argv[2]
def load(root):
    h = Path(root, "index.html").read_text(encoding="utf-8")
    s = h.index('<section id="compound-analyses"'); sec = h[s:h.index("</section>", s)]
    return {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}
cb, cn = load(b), load(n)
def txt(x): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()
for k in ("bexicaserin", "soticlestat", "carisbamate", "felbamate"):
    x, y = cb[k], cn[k]
    def part(c, pat):
        return re.findall(pat, c, re.S)
    tag = part(x, r'class="ca-tag">(.*?)<') == part(y, r'class="ca-tag">(.*?)<')
    strand = part(x, r'class="ca-strand">(.*?)<') == part(y, r'class="ca-strand">(.*?)<')
    links = part(x, r'href="([^"]+)"') == part(y, r'href="([^"]+)"')
    link_text = part(x, r'<a [^>]*>(.*?)</a>') == part(y, r'<a [^>]*>(.*?)</a>')
    # structure: tag sequence with text stripped
    skel = lambda c: re.sub(r">[^<]*<", "><", c)
    struct = skel(x) == skel(y)
    # other blocks identical except dd(first), details first p
    nxt = lambda c: part(c, r"<dt>What would move it forward</dt><dd>(.*?)</dd>")
    rq = lambda c: part(c, r"<strong>Research question</strong>(.*?)</p>")
    def det(c):
        d = re.search(r"<details[^>]*>(.*?)</details>", c, re.S).group(1)
        return re.findall(r"<p>(.*?)</p>", d, re.S)
    w = lambda p: len(txt(p).split())
    fx = part(x, r"<dt>What the analysis found</dt><dd>(.*?)</dd>")[0]
    fy = part(y, r"<dt>What the analysis found</dt><dd>(.*?)</dd>")[0]
    print(f"{k}: tag={tag} strand={strand} hrefs={links} linktext={link_text} skeleton={struct} next_step_same={nxt(x)==nxt(y)} research_q_same={rq(x)==rq(y)}")
    print(f"   first block words {w(fx)} -> {w(fy)}; detail first paragraph words {w(det(x)[0])} -> {w(det(y)[0])}; whole card words {w(x)} -> {w(y)}; detail all {w(re.search(r'<details.*?</details>', x, re.S).group(0))} -> {w(re.search(r'<details.*?</details>', y, re.S).group(0))}")
    print(f"   first block chars {len(txt(fx))} -> {len(txt(fy))}; detail paragraph 2.. same: {det(x)[1:] == det(y)[1:]}")
