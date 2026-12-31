"""Public mouse recording ancestry and conditional range result checks."""
from neighbor import *
from crossrun import selected,current
from slots import dump
import csv
def roster(partial=False):
    a=inventory()
    db=connect(Path(os.environ['SYNDB']))
    info={s:(age,ts)for s,age,ts in db.execute("select id,age,acq_timestamp from slice where species='mouse'")}
    a0=set(row['slice_id'] for j,row in selected())
    b0=set(row['slice_id']for row,_,_ in current.choose(Path(os.environ['SYNDB'])).values())
    sets={c:{g[0][1] for g in a.values()if g[0][5]==c}for c in ('ex','in')}
    for k,g in a.items():
        first=g[0];c=first[5];sl=first[1]
        if c not in sets:continue
        row=dict(cls=c,target=k,slice=sl,age=info[sl][0],routes=len(g),PV=sum(t[3]=='pvalb'for t in g),
                 cross_class=int(sl in (sets['ex']&sets['in'])),crossed=int(sl in a0),earlier=int(sl in b0))
        if not partial:
            d=read(k);assert [list(x)for x in g]==d['routes']
            # Canonicalize result rows before fingerprinting.
            for field in ('routes','pulses','response'):d[field].sort(key=lambda t:(t[0],t[6]if field=='pulses'else t[1],t[2]))
            row.update(pulses=len(d['pulses']),responses=len(d['response']),sha256=hashlib.sha256(json.dumps(d,sort_keys=True,separators=(',',':')).encode()).hexdigest())
        yield row
def brief(a):
    for c in ('ex','in'):
        z=[r for r in a if r['cls']==c]
        print(c,len(z),sum(t['routes']for t in z),min(t['age']for t in z if t['age']),max(t['age']for t in z if t['age']))
        for k in ('cross_class','crossed','earlier','any'):
            b=[r for r in z if (r['crossed']or r['earlier'])]if k=='any' else[r for r in z if r[k]]
            print(k,len(b),len(set(r['slice']for r in b)))
if __name__=='__main__':
    a=list(roster(len(sys.argv)>2));brief(a)
    dump(Path(sys.argv[1])/'neighbor_origin.tsv',a)
