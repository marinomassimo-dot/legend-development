"""Public Table 2 aggregate audit. Requires pdftotext. No per-person output."""
from pathlib import Path
import hashlib
import re
import sys
import csv
import subprocess

path, out = map(Path, sys.argv[1:])
assert hashlib.sha256(path.read_bytes()).hexdigest() == '7a05e44abaaa0c8b12347fbdf86e2158c6e0ce932a66b92a2d15826e755daa73'
txt = subprocess.check_output(['pdftotext', '-layout', '-f', '4', '-l', '4', str(path), '-'], text=True)
part = txt.split('Table 2. The effect',1)[1].split('KD: ketogenic diet',1)[0]
rows = []
for line in part.splitlines():
    m = re.fullmatch(r'\s*(\d+)\s+(\d+)\s*([ym])\s+(\d+)\s+(\d+)\s+(\d+|-)\s+(\d+|-)\s+(\d+)\s+(\d+)\s+(\d+)\s*',line)
    if not m:
        continue
    idx,age,u,pre,follow,b,c,bef,diet,after = m.groups()
    assert int(idx)==len(rows)+1
    # A dash has no numerical interpretation. Both calculations need numeric pairs.
    possible = (b!='-' and c!='-')
    direct = int(c)>50 if possible else False
    common = 2*(int(c)-int(b)) > 100-int(b) if possible else False
    rows.append((int(pre),int(follow),b!='-',c!='-',direct,common,int(after)<int(diet),
                 int(age)*(12 if u=='y' else 1)))
assert len(rows)==22
assert all(not x[3] or x[2] for x in rows)
def audit(tag, chosen):
    return [tag,len(chosen),*[sum(x[j] for x in chosen) for j in range(2,7)],
            min(x[1] for x in chosen),max(x[1] for x in chosen),min(x[7] for x in chosen),
            max(x[7] for x in chosen)]
with out.open('w',newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow('subset rows KD_numeric add_numeric direct_gt50 common_gt50 fewer_AED follow_min_m follow_max_m diet_age_min_m diet_age_max_m'.split())
    w.writerow(audit('all',rows))
    w.writerow(audit('KD_8_to_24_months',[x for x in rows if 8<=x[0]<=24]))
    w.writerow(audit('numeric_both',[x for x in rows if x[2] and x[3]]))
    w.writerow(audit('prior_numeric_only',[x for x in rows if x[2]]))
    w.writerow(audit('prior_dash',[x for x in rows if not x[2]]))
