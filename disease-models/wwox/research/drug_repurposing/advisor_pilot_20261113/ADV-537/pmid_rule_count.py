#!/usr/bin/env python3
"""ADV-537 (F): how many cards would fail a rule "a card prints at least one PMID per source-bearing sentence". Usage: pmid_rule_count.py <build>

A PMID is a pubmed.ncbi.nlm.nih.gov link or the text "PMID <6-9 digits>" anywhere in the card. The source-bearing text of a card is the text of its
dl.ca-facts boxes (Why it matters / What the analysis found / What is still uncertain / What would move it forward) plus the collapsed paragraph.
Three readings of the rule are counted; none is applied. Reads index.html only; writes nothing.
"""
import re
import sys
from html import unescape
from pathlib import Path

html = Path(sys.argv[1], "index.html").read_text(encoding="utf-8")
start = html.index('<section id="compound-analyses"')
section = html[start:html.index("</section>", start) + len("</section>")]
cards = {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', section, re.S)}
PMID = re.compile(r"PMID[:\s]*\d{6,9}|pubmed\.ncbi\.nlm\.nih\.gov/\d+")


def plain(fragment):
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def sentences(card):
    boxes = re.findall(r"<dd>(.*?)</dd>", card, re.S)
    summary = re.search(r"<summary>Evidence and scientific detail</summary>(?:<p>(.*?)</p>)?", card, re.S)
    texts = [plain(b) for b in boxes] + ([plain(summary.group(1))] if summary and summary.group(1) else [])
    return [s for t in texts for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", t) if len(s.split()) >= 4]


no_pmid_card = per_sentence_fail = with_pmid = 0
rows = []
for slug, card in cards.items():
    sents = sentences(card)
    has = bool(PMID.search(plain(card))) or bool(PMID.search(card))
    with_pmid += has
    no_pmid_card += not has
    carrying = sum(bool(PMID.search(s)) for s in sents)
    per_sentence_fail += carrying < len(sents)
    rows.append((slug, has, carrying, len(sents)))
print("cards", len(cards))
print("reading 1: at least one PMID anywhere on the card -> pass", with_pmid, "fail", no_pmid_card)
print("reading 2: every source-bearing sentence of the card carries a PMID -> fail", per_sentence_fail, "pass", len(cards) - per_sentence_fail)
print("cards with a PMID but not on every sentence:", sum(1 for _, h, c, n in rows if h and c < n))
print("cards whose text holds no sentence of 4+ words (nothing to source):", sum(1 for _, _, _, n in rows if n == 0))
for slug, has, c, n in sorted(rows):
    if has:
        print("  with PMID:", slug, f"{c}/{n} sentences")
