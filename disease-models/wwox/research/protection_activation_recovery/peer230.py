"""Directional specificity of a recurrent shunt contrast.
Run python3 peer230.py OUT from root with cycle 176/178 pinned files.
"""
from repeated216 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def panel(v,c,total):
    gl=np.log2(total[(total>0).all(1)])
    scale=np.median(gl-gl.mean(1,keepdims=True),0)
    names=[k for k,u in v.items()if min(u)>0]
    z=np.log2(np.stack([v[g]for g in names]))-scale
    return dict(zip(names,z[:,~c].mean(1)-z[:,c].mean(1)))
def run(out):
    cols,allx=counts()
    tags,cb=tagsets(cols)
    core={};rows=[];reg=[]
    for r in REGIONS:
        jj=design(cols,cb if r=='CB'else tags,[r])[0]
        u={g:v[jj]for g,v in allx.items()}
        core[r]=panel(u,~labels([cols[j]for j in jj])[0],np.stack(list(u.values())))
    for study,layer,x,c,total in readtissue(list(allx)):
        core[study+'.'+layer]=panel(x,c,total)
    for h in ['GAD2','GAD1','SLC32A1','ALDH5A1','median']:
        for name,d in core.items():
            value=d['ABAT']-d.get(h,0.)
            rows.append([name,h,len(d),2**d['ABAT'],2**d.get(h,0.),2**value,sum(v<d.get(h,0.)for v in d.values()),sum(v<=d['ABAT']for v in d.values())])
        if h=='median':continue
        sample=np.array(design(cols,cb,REGIONS))
        v=np.log2(allx['ABAT'][sample]/allx[h][sample])
        for i,k in enumerate(REGIONS):
            reg.append([h,k,*test(v[i],cb)])
            if k!='CB':reg.append([h,'CB_over_'+k,*test(v[-1]-v[i],cb)])
    save(out,'ref','study ref n numerator denominator ratio below_one at_most_ABAT',rows)
    save(out,'region','reference contrast fold low high male female sexbalanced extreme labels',reg)
    rr=[]
    for layer in ['coding','all']:
        s='.'+layer
        studies=['GSE158681'+s,'GSE158682'+s,'CTX','GSE156243.gene','PFC','HPC','GSE158681-nestin'+s,'GSE158681-null'+s,'CB']
        for k in [2,3,4,8,9]:
            ds=[core[m]for m in studies[:k]]
            g=sorted(set.intersection(*(set(d)for d in ds)))
            mat=np.array([[d[name]for d in ds]for name in g])
            for h in ['GAD2','GAD1','SLC32A1','ALDH5A1','median']:
                ref=mat[g.index(h)]if h!='median'else np.zeros(k)
                r=mat-ref
                expected=np.r_[-np.ones(min(k,8)),np.ones(max(0,k-8))]
                below=r*expected>0
                anchor=r[g.index('ABAT')]
                strong=below & ((r-anchor)*expected>=-1e-10)
                rr.append([layer,k,h,len(g),int(np.all(below,axis=1).sum()),int(np.all(strong,axis=1).sum()),int(np.all(below[g.index('ABAT')])),int(np.all(r*anchor>0,axis=1).sum())])
    save(out,'peers','method studies ref n directional at_least actual_pass same_as_observed',rr)
if __name__=='__main__':run(Path(sys.argv[1]))
