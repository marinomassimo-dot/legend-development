"""Descriptive joint comparisons with common tag-level permutations only.
From project root, python3 shared240.py OUT
"""
from repeated216 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
pairs=['ATP1A2/SLC1A2','ATP1A2/SLC1A3','ATP1A2/GLUL','ATP1A2/AS','SLC1A2/AS','SLC1A3/AS','GLUL/AS','GSR/SLC1A2','GSR/AS','GSR/SLC1A3','GJA1/AS','SLC7A11/SLC1A2','SLC7A11/AS']
def run(out):
    cols,x=counts()
    tags,cb=tagsets(cols)
    rows=[];regions=[]
    for group,reg in [(tags,REGIONS[:3]),(cb,REGIONS)]:
        jj=design(cols,group,reg)
        g,s,w,j=labels(['CTX_'+t for t in group])
        v={k:np.log2(x[k][jj])for k in sorted(set(' '.join(pairs).replace('/',' ').split())-{'AS'}|set('ALDH1L1 AQP4 SOX9 HEPACAM'.split()))}
        assert all(np.isfinite(q).all() for q in v.values())
        v['AS']=np.mean([v[k]for k in 'ALDH1L1 AQP4 SOX9 HEPACAM'.split()],0)
        obs=[];a=[]
        for pair in pairs:
            k,h=pair.split('/')
            A=v[k]-v[h]
            d=w@A.T
            z=d.mean(1)
            rng=d.max(1)-d.min(1)
            per=A.mean(0)
            def omit(i):
                t=np.arange(len(group))!=i
                return per[g&t].mean()-per[~g&t].mean()
            y=[omit(i)for i in range(len(group))]
            for i,r in enumerate(reg):
                regions.append([len(group),pair,r,2**d[j,i],2**(d[j,i]-d[j].mean()),sum(abs(d[:,i])>=abs(d[j,i])-1e-10),len(d)])
            a.append([len(group),pair,len(w),2**z[j],sum(abs(z)>=abs(z[j])-1e-10),sum(((d>0).all(1)|(d<0).all(1))),2**rng[j],sum(rng>=rng[j]-1e-10),2**omit(-1),2**min(y),2**max(y)])
            obs.append(z)
        # Standardized max over 13 related contrasts, exploratory sensitivity only.
        obs=np.stack(obs)
        norm=np.abs(obs)/np.sqrt((obs**2).mean(axis=1,keepdims=True))
        worst=norm.max(axis=0)
        for t,r in enumerate(a):rows.append(r+[sum(worst>=norm[t,j]-1e-10)])
    save(out,'joint','tags pair assignments equal_sex_fold at_least all_aligned_any_direction span at_least_span raw low high max_over_panel',rows)
    save(out,'region','tags pair region equal_sex_fold relative_to_average at_least assignments',regions)
if __name__=='__main__':run(Path(sys.argv[1]))
