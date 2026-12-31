"""Screening before visual data associations. Run VIS OUT. One selected mouse per donor."""
from visual266 import selected,get,Path,sys,json,np
from work373 import dump
def load(q):
    assets=selected(q,get(q))
    cells=[]
    for r,x in assets:
        f=q/'audited'/(r['cell_specimen_id']+'.json')
        if not f.exists():continue
        a=json.load(f.open())
        assert a['digest']==x['sha256_checksum']and a['protocols']=='C_and_X'
        z={}
        for u in a['rows']:
            if not u['stable'] or not 300<=u['pA']<=800:continue
            if u['pA']not in z:z[u['pA']]=np.array(u['f385'])
        cells.append(z)
    return cells
def run(q,out):
    data=load(q)
    print('eligible files',len(data))
    rows=[]
    for p in range(300,801,20):
        n=sum(p in z for z in data)
        if not n:continue
        for d in [0,1,2]:
            a=np.stack([z[p][d]for z in data if p in z])
            for s in (10,100):
                f=a[:,0]<s
                for when in (500,900):
                    late=a[:,2+(when==900)]>=3
                    cases=f.sum()
                    rows.append([p,d,s,when,len(data),n,cases,n-cases,late.sum(),sum(late&f),sum(~late&f),int(cases>=30 and min(sum(late&f),sum(~late&f))>=10)])
    dump(out/'read385.tsv','pA detector onset late files available first delayed_or_silent late_all late_initial failed_initial eligible',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
