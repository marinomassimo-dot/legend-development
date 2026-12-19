#!/usr/bin/env python3
"""ADV-683: how many commit candidates are unapplied, how long have they waited, how many are MAJOR. Read-only; reuses growth_anchors' own classification (the same one the backlog counter uses), adds ages and class.
usage: python3 -I ADV-683_census.py <repo root> [as-of ISO time]   (as-of defaults to the current UTC time)"""
import sys, re, subprocess, datetime, collections
from pathlib import Path
root = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(root / "framework/scripts"))
import growth_anchors as ga
asof = datetime.datetime.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
d = root / "disease-models/wwox/research/commit_candidates"
files = sorted(d.glob("*.md")); cands = [p for p in files if ga.CANDIDATE_STEM.match(p.stem)]
pending, unreadable, mention = ga.survey_candidates(root, "wwox"); pk = {ga.candidate_key(x) for x in pending}
print(f"as of {asof:%Y-%m-%d %H:%MZ}; directory {d.relative_to(root)}: {len(files)} .md files, {len(cands)} candidates by stem, {len(files) - len(cands)} not candidates ({', '.join(p.name for p in files if p not in cands)})")
print("staging/ present:", (root / "staging").is_dir())
how = collections.Counter(); rows = []
for p in cands:
    t = p.read_text(encoding="utf-8"); ident = ga.candidate_identity(p); k = ga.candidate_key(ident)
    st = ga.candidate_disposition(t); closed = k not in pk
    via = "disposition block" if ga.DISPOSITION_HEADING.search(t) else ("header status" if st == "closed" else "no lifecycle record")
    how[("closed" if closed else "pending", via)] += 1
    if not closed:
        added = subprocess.run(["git", "-C", str(root), "log", "--diff-filter=A", "--format=%aI", "--", str(p.relative_to(root))], capture_output=True, text=True).stdout.split()
        at = datetime.datetime.fromisoformat(added[-1]).astimezone(datetime.timezone.utc).replace(tzinfo=None) if added else None
        part2 = re.search(r"(?m)^(?:#{1,6}.*|\*\*.*)\bclass MAJOR\b|PART 2 — class MAJOR|class MAJOR under", t)
        disp = [m.group(0) for m in re.finditer(r"(?m)^\*\*Status:\*\*[^\n]{0,90}", t[t.rfind("## BATCH DISPOSITION"):])] if "## BATCH DISPOSITION" in t else []
        rows.append((ident, at, bool(part2), len(ga.DISPOSITION_HEADING.findall(t)), (disp[-1] if disp else "no disposition block")))
print("closed by own record:", sum(v for (s, _), v in how.items() if s == "closed"), {v_: n for (s, v_), n in how.items() if s == "closed"})
print("pending:", len(rows), {v_: n for (s, v_), n in how.items() if s == "pending"}, "| unreadable dispositions:", len(unreadable), "| closed only by a mention in the manifest:", len(mention))
print("\nUNAPPLIED, oldest first (age = since the file was first committed):")
for ident, at, major, nd, last in sorted(rows, key=lambda r: r[1] or asof):
    age = (asof - at) if at else None
    print(f"  {ident}\n     age {age.days} d {age.seconds // 3600} h" if age else f"  {ident}\n     age unknown", f"| MAJOR part: {'yes' if major else 'no'} | disposition blocks {nd} | last: {last[:80]}")
