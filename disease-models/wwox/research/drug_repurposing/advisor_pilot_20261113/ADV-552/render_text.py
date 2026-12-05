"""ADV-544: print selected cards as a reader sees them (tag, title, boxes, links with visible label and target) from the per-card .html of the Pages build.
usage: render_text.py <cards dir> slug [slug ...]"""
import re, sys, html
from pathlib import Path
d = Path(sys.argv[1])
for s in sys.argv[2:]:
    h = (d / (s + ".html")).read_text(encoding="utf-8")
    print("=" * 20, s)
    print("TAG:", re.search(r'class="ca-tag">(.*?)</span>', h).group(1))
    print("TITLE:", html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h4>(.*?)</h4>", h, re.S).group(1))))
    st = re.search(r'<p class="ca-strand">(.*?)</p>', h, re.S)
    if st: print("STRAND:", html.unescape(st.group(1)))
    ro = re.search(r'<p class="ca-role">(.*?)</p>', h, re.S)
    if ro: print("ROLE:", html.unescape(ro.group(1)))
    for t, v in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", h, re.S):
        v = html.unescape(re.sub(r"<[^>]+>", "", v))
        print("[%s] %s   (%d chars, %d words)" % (t, v, len(v), len(v.split())))
    lk = re.search(r'<div class="ca-links">(.*?)</div>', h, re.S).group(1)
    print("CARD LINKS:", [(html.unescape(re.sub(r"<[^>]+>", "", m[1])), m[0]) for m in re.findall(r'<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>', lk, re.S)])
    det = re.search(r"<details>(.*?)</details>", h, re.S)
    if det:
        dd = det.group(1)
        print("DETAIL SUMMARY:", html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<summary>(.*?)</summary>", dd, re.S).group(1))))
        for p in re.findall(r"<p>(.*?)</p>", dd, re.S):
            print("DETAIL P:", html.unescape(re.sub(r"<[^>]+>", "", p)))
        for href, lab in re.findall(r'<li><a href="([^"]*)"[^>]*>(.*?)</a></li>', dd, re.S):
            print("DETAIL LINK: label=%r -> %s" % (html.unescape(re.sub(r"<[^>]+>", "", lab)), href.replace("https://github.com/marinomassimo-dot/legend-development/blob/main/disease-models/wwox/research/drug_repurposing/", "REPO:")))
