"""Directional reference screen. From root python3 specific237.py OUT"""
from repeated216 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def run(out):
    cols,m=counts();tags,_=tagsets(cols)
    ii=design(cols,tags,['CTX'])[0]
    target={'CTX':({g:u[ii]for g,u in m.items()},~labels([cols[i] for i in ii])[0])}
    for st,ly,u,c,total in readtissue(list(m)):
        if st+'.'+ly in ('GSE158681.coding','GSE158682.coding','GSE156243.gene'):target[st]=(u,c)
    assert len(target)==4
    names=sorted(set.intersection(*[{g for g,v in u.items()if min(v)>0}for u,c in target.values()]))
    d={}
    for st,(u,c) in target.items():
        L=np.log2(np.array([u[g]for g in names]))
        def f(i):
            keep=np.arange(len(c))!=i
            return L[:,keep&~c].mean(1)-L[:,keep&c].mean(1)
        d[st]=np.stack([f(i)for i in range(-1,len(c))])
    outp=[];members=[]
    for group in [list(target),[s for s in target if s!='CTX']]:
        for den in ['SLC1A2','SLC1A3','GSR']:
            h=names.index(den)
            v=np.vstack([d[s]-d[s][:,h,None] for s in group])
            full=np.stack([d[s][0]-d[s][0,h]for s in group])
            j=names.index('GSR'if den!='GSR'else 'SLC1A2')
            expected=-1 if den=='GSR'else 1
            r=v*expected
            members.extend([[len(group),den,names[x],*(2**d[s][0,x]/2**d[s][0,h] if s in group else np.nan for s in target)]for x in np.flatnonzero((r>=r[:,j,None]-1e-10).all(0)) if x!=h])
            outp.append([','.join(group),den,len(names)-1,sum((full*expected>0).all(0)),sum((r>0).all(0)),sum((r>=r[:,j,None]-1e-10).all(0)),int(all(r[:,j]>0)),2**v[:,j].min(),2**v[:,j].max()])
    save(out,'specific','studies ref others expected_main expected_all as_extreme_including_target target_all min max',outp)
    save(out,'members','n denominator gene '+' '.join(target),members)
if __name__=='__main__':run(Path(sys.argv[1]))
