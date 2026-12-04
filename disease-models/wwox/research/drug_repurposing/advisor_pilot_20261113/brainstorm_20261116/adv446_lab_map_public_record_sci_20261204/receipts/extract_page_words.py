#!/usr/bin/env python3
"""ADV-446: write the words of the saved repository pages that the map quotes.

Usage: python3 -I extract_page_words.py RAW_DIR OUT.md
"""
import html
import re
import sys

R, out = sys.argv[1], sys.argv[2]


def text(name):
    t = open(R + "/" + name, errors="ignore").read()
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))


L = ["# Words of the saved repository pages (2026-12-04 UTC), as quoted by the map\n"]
for n, label in [("allele_7541100.html", "MGI allele page MGI:7541100 (Wwox<em1Mald>)"),
                 ("allele_5819376.html", "MGI allele page MGI:5819376 (Wwox<tm1.1Lhsu>)"),
                 ("allele_5819378.html", "MGI allele page MGI:5819378 (Wwox<tm2.1Lhsu>)")]:
    s = text(n)
    i = s.find("Mutation details")
    j = s.find("Mouse Strains:")
    L.append("## " + label)
    L.append("- mutation words: " + s[i:i + 260])
    L.append("- IMSR block words: " + s[j:j + 170] + "\n")
s = text("allele_7541100.html")
k = s.find("Synonyms")
L.append("- MGI:7541100 header: " + s[k - 60:k + 120] + "\n")
for n, label in [("r_6593149f.html", "Addgene query q=WWOX"), ("ag2.html", "Addgene query q=wwox AAV"),
                 ("ag3.html", "Addgene query q=WW domain-containing oxidoreductase")]:
    t = open(R + "/" + n, errors="ignore").read()
    m = re.search(r"(\d+) results?", t)
    items = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t[x.start():x.start() + 900])))[:160]
             for x in re.finditer(r'class="search-result-item"', t)]
    L.append("## " + label)
    L.append("- count string: " + (m.group(0) if m else "none"))
    for it in items:
        L.append("- item: " + it)
    L.append("")
for n, label in [("emma.html", "Infrafrontier search?keyword=Wwox"), ("r_70f84dc0.html", "RGD gene report id=621152")]:
    t = open(R + "/" + n, errors="ignore").read()
    L.append("## " + label + "\n- bytes " + str(len(t)) + "; contains 'Wwox': " + str("Wwox" in t) + "; client-rendered shell, no record text read\n")
open(out, "w").write("\n".join(L) + "\n")
print("ok")
