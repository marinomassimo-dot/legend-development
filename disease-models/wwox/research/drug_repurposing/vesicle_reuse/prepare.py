"""Public S15 event lists. Read only pretreatment completed intervals for this comparison."""
from pathlib import Path
import sys, csv
here=Path(__file__).resolve().parent
sys.path.extend(str(here.parent/d) for d in ('vesicle_modes','vesicle_thiol'))
from observed import extract,cols

def export(book,folder):
    folder.mkdir(exist_ok=True,parents=True)
    data=list(extract(book))
    for label in cols:
        rows=[(int(m=='ON'),int(t)) for k,m,p,_,_,times,_,_ in data if p=='pre' and k==label for t in times]
        (folder/(label+'.txt')).write_text(''.join(f'{m} {t}\n' for m,t in rows))
    with open(here.parent/'vesicle_modes/reserve_leak.tsv') as f:
        cases=[r for r in csv.DictReader(f,delimiter='\t') if r['n']=='4']
    assert len(cases)==81
    with open(folder/'held.txt','w') as f:
        for i,r in enumerate(cases,1):
            keys='rate slots gap policy clock action reuse_bout'.split()
            print(i,*(r[k] for k in keys),file=f)
if __name__=='__main__':export(*map(Path,sys.argv[1:]))
