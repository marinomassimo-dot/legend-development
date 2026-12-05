#!/usr/bin/env python3
"""ADV-520: automated before/after comparison of two built Pages directories and of the register.

Usage: verify_after.py <base Pages dir> <new Pages dir> <changes.tsv> <old README> <new README>
Checks: (1) same card ids, (2) the tag of every card identical, (3) the changed cards are exactly the cards of
changes.tsv, (4) at sentence level only the matched sentences differ (old sentence -> new sentence, nothing else),
(5) the part of the section outside the cards is byte-identical, (6) the register differs only on the lines of
changes.tsv and, on each, only by the sentence, (7) no digit enters the new sentences.
"""
import sys, re, csv, html
from pathlib import Path

base, new, changes_path, old_readme, new_readme = sys.argv[1:6]


def section(root):
    h = Path(root, "index.html").read_text(encoding="utf-8")
    s = h.index('<section id="compound-analyses"')
    return h[s:h.index("</section>", s) + len("</section>")]


CARD = re.compile(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', re.S)
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"(\[])")
plain = lambda v: " ".join(html.unescape(re.sub(r"<[^>]+>", " ", v)).split())
sb, sn = section(base), section(new)
cb = {m.group(1): m.group(0) for m in CARD.finditer(sb)}
cn = {m.group(1): m.group(0) for m in CARD.finditer(sn)}
rows = list(csv.DictReader(open(changes_path), delimiter="\t"))
exp = {r["slug"]: r for r in rows}
ok = True


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" " + detail if detail else ""))


check("card ids identical", set(cb) == set(cn), f"({len(cb)} base, {len(cn)} new)")
tag = lambda c: re.search(r'<span class="ca-tag">(.*?)</span>', c).group(1)
moved = [k for k in cb if tag(cb[k]) != tag(cn[k])]
check("tag identical for all cards", not moved, f"({len(cb)} cards; moved: {moved})")
changed = sorted(k for k in cb if cb[k] != cn[k])
check("changed cards == cards of changes.tsv", set(changed) == set(exp), f"({len(changed)} changed, {len(exp)} listed)")
# the order of cards inside the section (group membership) is the page order: compare the id sequence
check("card order identical (group membership and alphabetical order)", [m.group(1) for m in CARD.finditer(sb)] == [m.group(1) for m in CARD.finditer(sn)])
check("section outside the cards byte-identical", CARD.sub("", sb) == CARD.sub("", sn))
bad = []
for k in changed:
    old_s = [s for s in SENT.split(plain(cb[k])) if s]
    new_s = [s for s in SENT.split(plain(cn[k])) if s]
    gone = sorted(set(old_s) - set(new_s))
    came = sorted(set(new_s) - set(old_s))
    r = exp.get(k)
    if r is None:
        bad.append((k, "not listed"))
        continue
    old_sentence, new_sentence = r["old_sentence"], r["new_sentence"]
    # the sentence can sit in two places on a card (a visible box and the collapsed paragraph) with different neighbours,
    # so every vanished text must contain the old sentence and map to an arrived text by that one substitution
    if not (gone and len(gone) == len(came) and all(old_sentence in x for x in gone)
            and sorted(x.replace(old_sentence, new_sentence) for x in gone) == came):
        bad.append((k, "other sentence differs"))
check("sentence level: only the matched sentence differs on every changed card", not bad, str(bad))
# the literal text of the changed card, with the old sentence put back, equals the base card text
back = [k for k in changed if plain(cn[k]).replace(exp[k]["new_sentence"], exp[k]["old_sentence"]) != plain(cb[k])]
check("changed card with old sentence put back == base card text (visible and collapsed text)", not back, str(back))
o, n = Path(old_readme).read_text().split("\n"), Path(new_readme).read_text().split("\n")
check("register: same number of lines", len(o) == len(n))
diff = [i for i in range(min(len(o), len(n))) if o[i] != n[i]]
check("register: differing lines == lines of changes.tsv", set(i + 1 for i in diff) == set(int(r["line"]) for r in rows), f"({len(diff)} lines)")
check("register: each differing line equals the old line with only the sentence replaced",
      all(o[int(r["line"]) - 1].replace(r["old_sentence"], r["new_sentence"], 1) == n[int(r["line"]) - 1] for r in rows))
check("no digit enters the new sentences", all(not re.search(r"\d", r["new_sentence"]) or re.search(r"\d", r["old_sentence"]) for r in rows))
print("ALL PASS" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
