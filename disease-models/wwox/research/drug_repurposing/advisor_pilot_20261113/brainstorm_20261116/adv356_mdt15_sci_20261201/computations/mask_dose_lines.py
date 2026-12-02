import re
import sys

unit = r"(?:mg|µg|μg|ug|ng|g|mcg|mmol|µmol|μmol|umol|nmol|mEq|µM|μM|uM|nM|mM|pM|IU|ml|mL|µL)(?:\s*(?:/|·|⋅)\s*(?:kg|day|d|L|l|ml|mL|dL|h|m2|m²)(?:\^?-?1)?)*(?![A-Za-z])"
num = r"[<>~≈≤≥]?\s*\d+(?:[.,]\d+)?(?:\s*(?:-|–|—|to|±)\s*\d+(?:[.,]\d+)?)?"
q = re.compile(num + r"\s*\\?\s*" + unit)
drop = re.compile(r"(?i)\b(dos(?:e|es|ed|ing|age)|regimen|titrat\w*|loading|b\.?i\.?d|t\.?i\.?d|once daily|twice daily|per day|trough|Cmax|AUC)\b|mg/kg")
n = m = 0
out = open(sys.argv[2], "w", encoding="utf-8")
for i, line in enumerate(open(sys.argv[1], encoding="utf-8"), 1):
    line = line.rstrip("\n")
    if drop.search(line):
        parts = re.split(r"(?<=[.;|])\s+", line)
        line = " ".join(p if not drop.search(p) else "[DOSE-SENTENCE REMOVED]" for p in parts)
        n += 1
    line, k = q.subn("[Q]", line)
    m += k
    out.write(f"{i}\t{line}\n")
print(f"filtered lines={n} masked quantities={m}")
