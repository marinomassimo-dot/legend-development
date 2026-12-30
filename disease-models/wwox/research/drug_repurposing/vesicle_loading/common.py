from pathlib import Path
import csv, hashlib
import numpy as np
def save(p,head,rows):
    p=Path(p)
    tmp=p.with_suffix('.partial')
    with tmp.open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(head.split())
        for row in rows:
            assert len(row)==len(head.split()), row
            writer.writerow([('NA' if not np.isfinite(x) else round(float(x),6)) if isinstance(x,(float,np.floating)) else x for x in row])
    tmp.replace(p)
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
