"""ADV-544 selection step: from pool A (exclusion_scan.py output) rank the never-read cards by the number of DISTINCT SOURCES (link targets) named in the register cell.
Register cell = the line of continuous_compounds/README.md 'Current checkpoint' that begins with the compound's bold label (programme cards), or the row of
'Comparisons by research question' (comparison cards, reference column), or the cycle_20261123 table row; all markdown-link targets of that cell are counted once each.
Rendered links = <li><a> targets in the card's 'Evidence and scientific detail' block (what a reader sees). Only COUNTS are printed: no cell text is shown
(the cold reading comes first). Exclusions (b): ADV-536's four, ADV-537's twelve changed, ADV-538's four, taurine.
usage: rank_pool.py <exclude.json> <cards dir> <drug_repurposing dir>"""
import re, json, sys
from pathlib import Path
res = json.load(open(sys.argv[1])); cards = Path(sys.argv[2]); dr = Path(sys.argv[3])
EXCL = {"carbenoxolone", "nicotinamide_riboside", "hydroxocobalamin", "d_mannose",           # ADV-536
        "ascorbic_acid", "oxcarbazepine", "squalene", "valproate", "ifenprodil", "nbqx", "taurine", "traxoprodil",  # ADV-537 changed (12 incl. 536 overlap)
        "magnesium_chloride", "levacetylleucine", "levetiracetam", "palmitoylethanolamide",  # ADV-538
        "brivaracetam","l_leucine","l_ergothioneine","sodium_dichloroacetate","topiramate","dimethyl_fumarate",  # ADV-544
        "tideglusib","tiagabine","carisbamate","riboflavin","citicoline",  # ADV-545 (+ nicotinamide_riboside, palmitoylethanolamide above)
        "sapropterin","metformin","anakinra","rt001","sultiame","n_acetylneuraminic_acid"}  # ADV-548 (slugs checked below)
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)\)")
reg = (dr / "continuous_compounds/README.md").read_text(encoding="utf-8")
prog, _, check = reg.partition("## Current checkpoint")
_, _, comp = reg.partition("\n## Comparisons by research question\n")
cyc_p = dr / "cycle_20261123/README.md"
cyc = cyc_p.read_text(encoding="utf-8") if cyc_p.is_file() else ""
def key(s): return re.sub(r"[^a-z0-9]+", " ", s.casefold().replace("β", "beta")).strip()
rows = []
for slug, title, tier, hits in res:
    if slug in EXCL:
        continue
    h = (cards / (slug + ".html")).read_text()
    det = re.search(r"<details>(.*?)</details>", h, re.S)
    rend = len(set(re.findall(r'<li><a href="([^"]+)"', det.group(1)))) if det else 0
    cell = ""; where = "none"
    for line in check.splitlines():
        m = re.match(r"\*\*(.+?)\*\*\s*(.*)", line)
        if m and key(re.split(r"\s+(?:parked|deferred|retained)\b", m.group(1).split(": ", 1)[-1], maxsplit=1, flags=re.I)[0]) in (key(title), key(slug)):
            cell = line; where = "checkpoint"; break
    if not cell:
        for line in comp.splitlines():
            if line.startswith("|") and line.strip("|").split("|")[0].strip() == slug:
                cell = line; where = "comparison-row"; break
    if not cell:
        for line in cyc.splitlines():
            if line.startswith("|") and key(line.strip("|").split("|")[0]) == key(title):
                cell = line; where = "cycle-row"; break
    tg = set(LINK.findall(cell))
    pm = set(re.findall(r"PMID[:\s]*(\d{6,9})", cell)) | set(re.findall(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", cell))
    tag = re.search(r'class="ca-tag">(.*?)</span>', h).group(1)
    ex = bool(re.search(r"<h4>", h))
    facts = re.search(r'<dl class="ca-facts">(.*?)</dl>', h, re.S)
    nwords = len(re.sub(r"<[^>]+>", " ", h).split())
    reg_row = "registered-source-row" if where in ("comparison-row", "cycle-row") else ("checkpoint-line" if where == "checkpoint" else "none")
    rows.append((slug, tag, where, len(tg), len(pm), rend, nwords, tier, ";".join(sorted(set(x.split("/")[0] for x in hits)))))
rows.sort(key=lambda r: (-r[3], -r[5], r[0]))
print("pool A minus (b):", len(rows))
print("rank | slug | tag | cell | targets | PMIDs | rendered | words | tier | hit folders/files")
for i, r in enumerate(rows, 1):
    print(i, *r, sep=" | ")
