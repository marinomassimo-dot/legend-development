"""ADV-515: card-by-card comparison of the base and new Pages sections.

For every card whose HTML differs: (a) is the new card exactly the base card with only the collapsed
paragraph removed? (b) is every sentence of the removed paragraph still present in the new card text?
Lists any card where a sentence would be lost. Also prints section SHA-256, bytes and card counts.
Usage: python3 -I compare_removed.py <base_pages_dir> <new_pages_dir>
"""
import hashlib
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from classify import SPLIT, cards, norm, parts, section  # noqa: E402

sections = {n: section(d) for n, d in (("base", sys.argv[1]), ("new", sys.argv[2]))}
for n, s in sections.items():
    print(n, "cards", len(cards(s)), "section sha256", hashlib.sha256(s.encode()).hexdigest(), "bytes", len(s.encode()))
b, n = cards(sections["base"]), cards(sections["new"])
print("added", sorted(set(n) - set(b)), "| removed", sorted(set(b) - set(n)))
changed = sorted(k for k in set(b) & set(n) if b[k] != n[k])
print("cards changed", len(changed))
only_para, lost = [], []
for slug in changed:
    _, para, _ = parts(b[slug])
    stripped = b[slug].replace(f"<p>{para}</p>", "", 1)
    stripped_no_details = re.sub(r"<details><summary>[^<]*</summary></details>", "", stripped)
    only_para.append(slug) if n[slug] in (stripped, stripped_no_details) else print("NOT only the paragraph:", slug)
    rest = norm(n[slug])
    missing = [s for s in SPLIT.split(norm(para)) if s and s not in rest]
    if missing:
        lost.append((slug, missing))
print("changed cards that differ only by the removed collapsed paragraph:", len(only_para), "of", len(changed))
print("changed cards where a removed sentence is absent from the new card:", len(lost))
for slug, missing in lost:
    print(" LOST", slug, missing)
unchanged_with_para = [k for k in b if k not in changed and parts(b[k])[1]]
print("cards with a collapsed paragraph left unchanged:", len(unchanged_with_para))
