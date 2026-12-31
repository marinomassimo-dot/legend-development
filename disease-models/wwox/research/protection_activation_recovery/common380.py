"""Public Kv3 genetic-model workbook, fixed set of recordings. Also summarize both published-input local priorities."""
from synapse375 import verified,parse,re,np,sys,Path,dump
import json,itertools
def run(cache,out):
    f=verified(cache,'raw.xlsx','9e0ed68fe28062b4a443445cd17805f8ef481ab0dc8a6bc555a0626b5c90fe7d')
    ans=[]
    for j in range(11,15):
        r=parse(f,j)
        age='P16-21' if j<13 else 'P32-42'
        group='WT'if j%2 else 'A421V'
        date=2 if j==11 else 3
        cols=[k[:-1]for k in r if re.fullmatch('(?:[D-Z]|[A-Z]{2})'+str(date),k)]
        dates=np.array([r[i+str(date)]for i in cols])
        waves={}
        for hz in (20,40,80,120):
            start,=[int(k[1:]) for k,v in r.items()if k.startswith('B')and k[1:].isdigit()and v==str(hz)+' Hz'and 15<int(k[1:])<80]
            size=hz//4
            assert np.array_equal([r.get('C'+str(start+i)) for i in range(size)],np.arange(1,size+1))
            amp=lambda val:-val if isinstance(val,float)else np.nan
            waves[hz]=np.array([[amp(r.get(c+str(t))) for t in range(start,start+size)]for c in cols])
        ends=np.column_stack([x[:,h//5]for h,x in waves.items()])
        for name,keep in [('observed200',np.isfinite(ends).all(1)),('complete',np.isfinite(np.column_stack(list(waves.values()))).all(1))]:
            x=ends[keep]
            for i,hz in enumerate((40,80,120),1):
                d=x[:,i]-x[:,0]
                ans.append([age,group,name,len(x),len(np.unique(dates[keep])),hz,x[:,0].mean(),x[:,i].mean(),d.mean(),np.median(d),sum(d<0),sum((np.diff(x,axis=1)<0).all(1))])
    dump(out/'common380.tsv','age group coverage pairs dates Hz from20 atHz change median decline all_decreases',ans)
    p=Path(__file__).resolve().parent.parent/'resilience_combinations'
    def read(q):
        z=json.loads((p/q/'2026-12-31.17.json').read_text())
        if q:z=z['rows']
        return {r['id']:r['rank'] for r in z}
    m,v=read(''),read('delivery')
    assert set(m)==set(v) and {i for i in m if m[i]!=None}=={i for i in v if v[i]!=None}
    ranked=sorted(i for i in m if m[i]!=None)
    rows=[]
    for title,ids in [('all',ranked),('NAC',[i for i in ranked if 'nac' in i.split('-')])]:
        z=np.array([(np.sign(m[i]-m[j]),np.sign(v[i]-v[j]))for i,j in itertools.combinations(ids,2)])
        a,b=z.T
        rows.append([title,len(ids),len(z),sum(a*b>0),sum(a*b<0),sum((a==0)&(b!=0)),sum((b==0)&(a!=0)),sum((a==0)&(b==0)),sum(m[i]<=3 and v[i]<=3 for i in ids)])
    dump(out/'ranks380.tsv','set n comparisons aligned reversed mechanism_tie delivery_tie both_tied both_rank3_or_better',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

def dependencies(out):
    base=Path(__file__).parent
    records=[json.loads(f.read_text())for i in range(357,380)for f in base.glob('*'+str(i)+'.finding.json')]
    assert len(records)==94
    rows=[]
    for src in ['pmid-33184512','pmid-42039528','pmid-41705663','gse158681|gse158682','pmid-39942681']:
        pick=[r for r in records if set(src.split('|')).intersection(r['evidence_sets'])]
        rows.append([src,len(pick),sum(set(r['evidence_sets']).issubset(src.split('|'))for r in pick)])
    dump(out/'families380.tsv','tag records sole_family',rows)
if __name__=='__main__':dependencies(Path(sys.argv[2]))
