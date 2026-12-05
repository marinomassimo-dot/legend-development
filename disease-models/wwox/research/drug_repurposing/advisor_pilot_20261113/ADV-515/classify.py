"""ADV-515: classify what the collapsed 'Evidence and scientific detail' paragraph repeats.

Usage: python3 -I classify.py <pages_dir> [<out_json>]
Reads <pages_dir>/index.html, takes the compound-analyses section, and for every card with a
collapsed paragraph (the first <p> of <details> that is not the 'Research question' line)
compares each sentence with the remaining text of the same card (visible boxes, strand, role,
research question, link labels). Sentences are split with the generator's own rule.
"""
import html as H
import json
import re
import sys
from pathlib import Path

SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z])")


def norm(s: str) -> str:
    return " ".join(H.unescape(re.sub(r"<[^>]+>", " ", s)).split())


def section(root: str) -> str:
    page = Path(root, "index.html").read_text(encoding="utf-8")
    start = page.index('<section id="compound-analyses"')
    return page[start:page.index("</section>", start) + len("</section>")]


def cards(sec: str) -> dict:
    return {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}


def parts(card: str):
    facts = re.search(r'<dl class="ca-facts">(.*?)</dl>', card, re.S)
    boxes = re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", facts.group(1), re.S) if facts else []
    det = re.search(r"<details><summary>.*?</summary>(.*?)</details>", card, re.S)
    para = None
    if det:
        first = re.match(r"<p>(?!<strong>Research question</strong>)(.*?)</p>", det.group(1), re.S)
        if first:
            para = first.group(1)
    return boxes, para, det.group(1) if det else ""


def classify(root: str) -> dict:
    out = {}
    for slug, card in cards(section(root)).items():
        boxes, para, det = parts(card)
        if para is None:
            continue
        visible = " ".join(norm(v) for _, v in boxes)
        other = norm(card.replace(para, "", 1))  # whole card text except the paragraph itself
        p = norm(para)
        sents = [s for s in SPLIT.split(p) if s.strip()]
        in_box = [s in visible for s in sents]
        in_card = [s in other for s in sents]
        headings = [norm(h) for h, _ in boxes]
        if all(in_card):
            kind = "identical"
        elif any(in_card):
            kind = "partly_different"
        else:
            kind = "not_present_elsewhere"
        out[slug] = dict(
            kind=kind, n_sent=len(sents), n_in_visible_boxes=sum(in_box), n_in_card=sum(in_card),
            has_why_box=("Why it matters" in headings), headings=headings,
            lost_if_removed=[s for s, k in zip(sents, in_card) if not k],
            paragraph=p,
        )
    return out


if __name__ == "__main__":
    res = classify(sys.argv[1])
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    total = len(cards(section(sys.argv[1])))
    print("cards", total, "| cards with a collapsed paragraph", len(res))
    for why in (False, True):
        sub = {k: v for k, v in res.items() if v["has_why_box"] == why}
        tally = {}
        for v in sub.values():
            tally[v["kind"]] = tally.get(v["kind"], 0) + 1
        print("has 'Why it matters' box =", why, "| cards", len(sub), "|", tally)
