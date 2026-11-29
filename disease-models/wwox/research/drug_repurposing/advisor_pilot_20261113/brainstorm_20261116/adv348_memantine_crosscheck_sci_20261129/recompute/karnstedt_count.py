import re
import sys

sys.path.insert(0, sys.argv[2])
import xlsx_rows

data = xlsx_rows.load(sys.argv[1])
rows = list(data.values())[0]
ids = rows[3]
ages = rows[24]
concl = rows[38]
seiz = rows[42]


def months(s):
    if s is None:
        return None
    s = str(s).lower().replace("~", "").replace("ca.", "").strip()
    y = re.search(r"(\d+)\s*(y|years?)", s)
    m = re.search(r"(\d+)\s*m(?!g)", s)
    if not y and not m:
        return None
    return (int(y.group(1)) * 12 if y else 0) + (int(m.group(1)) if m else 0)


n_total = 0
under6 = []
stated = []
for c in sorted(ids):
    if c == 1:
        continue
    ident = ids.get(c)
    if ident in (None, "None"):
        continue
    n_total += 1
    mo = months(ages.get(c))
    if mo is not None:
        stated.append((ident, mo))
        if mo < 72:
            under6.append((ident, mo, str(concl.get(c)).strip(), str(seiz.get(c))[:30]))
print("individuals", n_total, "with parseable start age", len(stated))
print("under 6 y (months):", len(under6))
for u in sorted(under6, key=lambda x: x[1]):
    print(u)
print("under 24 months:", sum(1 for _, m in stated if m < 24), " under 12 months:", sum(1 for _, m in stated if m < 12))
