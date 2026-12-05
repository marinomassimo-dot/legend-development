"""ADV-556: what would building the clemastine card from its second checkpoint line change (not applied). Read-only; works on a temporary copy of the register.
usage: scan_clemastine_from_second_line.py <repo root>"""
import sys, tempfile, os
from pathlib import Path
root = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(root / "framework/scripts"))
import repurposing_compound_analyses as r
dr = root / "disease-models/wwox/research/drug_repurposing"
text = (dr / "continuous_compounds/README.md").read_text(encoding="utf-8")
lines = text.split("\n")
first = [i for i, l in enumerate(lines) if l.startswith("**Completed targeted follow-up: clemastine.**")]
assert len(first) == 1
with tempfile.TemporaryDirectory() as d:
    tmp = Path(d)
    (tmp / "continuous_compounds").mkdir()
    for child in (dr / "continuous_compounds").iterdir():
        if child.name != "README.md":
            os.symlink(child, tmp / "continuous_compounds" / child.name)
    (tmp / "continuous_compounds/README.md").write_text("\n".join(l for i, l in enumerate(lines) if i != first[0]), encoding="utf-8")
    for name in dr.iterdir():
        if name.name != "continuous_compounds" and not (tmp / name.name).exists():
            os.symlink(name, tmp / name.name)
    ac = r.programme_cards(tmp); print("keys with clem:", [k for k in ac if "clem" in k], "n=", len(ac)); alt = ac["clemastine"]
cur = r.programme_cards(dr)["clemastine"]
for key in ("group", "decision", "result", "strand", "question"):
    print(f"{key}: current={cur[key]!r}\n   {'':{len(key)}}  second-line={alt[key]!r}")
print("links current:", sorted(cur["links"]))
print("links second-line:", sorted(alt["links"]))
