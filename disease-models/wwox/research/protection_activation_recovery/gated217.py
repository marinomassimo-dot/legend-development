"""Cross-model assessment of a post hoc Gja1 and Slc6a11 pairing.
python3 gated217.py OUTPUT from project root
"""
from repeated216 import *
import glial201 as gl
from itertools import combinations
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def rank(x):return np.array([sum(x<a)+.5*sum(x==a)for a in x])
def rho(x,y):
    if min(len(x),len(y))<3 or len(set(x))<2 or len(set(y))<2:return np.nan
    return np.corrcoef(rank(x),rank(y))[0,1]
pans=dict(panels,INH='GAD1 GAD2 SLC32A1',AS3='ALDH1L1 SOX9 HEPACAM',AS4='SLC1A2 KCNJ10 SLC4A4')
fields='GJA1 GJB6 SLC6A11 SLC6A1 MAOB ADK ADORA1'.split()
extra=sorted(set(fields+' '.join(pans.values()).split()))
def levels(x):
    ln={g:np.log2(v)if min(v)>0 else np.full(len(v),np.nan)for g,v in x.items()}
    for k,w in pans.items():ln[k]=np.mean([ln[i]for i in w.split()],axis=0)
    pairs=['SLC6A11/GJA1','SLC6A11/GJB6','SLC6A11/MAOB','SLC6A1/INH','SLC6A11/SLC6A1','SLC6A11/ADK']
    pairs.extend(f+'/'+r for f in ['SLC6A11','GJA1','MAOB','ADK']for r in ['AS','AS2','AS3','AS4'])
    return {f:ln[f.split('/')[0]]-ln[f.split('/')[1]]for f in pairs}
def run(out):
    tag=[];transfer=[];cc=[];obs=[]
    names,dd=counts();tags,cb=tagsets(names)
    for rs,t in [(REGIONS[:3],tags)]+[((s,),cb if s=='CB'else tags)for s in REGIONS]:
        use=design(names,t,rs)
        m,sex,q,k=labels(['CTX_'+s for s in t])
        L={g:np.exp2(np.log2(dd[g][use]).mean(0)) if np.all(dd[g][use]>0)else np.zeros(len(t))for g in extra}
        values=levels(L);key=rs[0] if len(rs)==1 else 'combined'
        for f,v in values.items():
            if np.isfinite(v).all():tag.append([key,f,*test(v,t)])
        for u,w in product(['AS','AS2','AS3','AS4'],repeat=2):
            a=values['SLC6A11/'+u];b=values['GJA1/'+w]
            for mask,name in [(m,'P47T'),(~m,'WT'),(m|~m,'both')]:
                if not(np.isfinite(a).all()and np.isfinite(b).all()):continue
                cc.append([key,u,w,name,sum(mask),rho(a[mask],b[mask]),np.corrcoef(a[mask],b[mask])[0,1]])
    for model,layer,x,c,allrows in readtissue(extra):
        for f,v in levels(x).items():
            if not np.isfinite(v).all():continue
            df=lambda ok:2**(v[ok&~c].mean()-v[ok&c].mean())
            h=[df(np.arange(len(c))!=j)for j in range(len(c))]
            transfer.append([model,layer,f,df(c|~c),min(h),max(h)])
    gl.targets=[k for k in fields if k!='SLC6A1']
    assert not set(gl.targets)&set(gl.annot)
    d,g,z=gl.extract();f=z[:,:len(gl.targets)]
    for key,level,state in gl.classify(z):
        ok=level=='Astro'
        if not ok.any():continue
        for bins,rs in product([1,5,10],[0,1]):
            h=np.searchsorted(np.quantile(d[ok],np.arange(1,bins)/bins),d)+bins*(state['reactive']>0)*rs
            counts2=np.bincount(h[ok]*2+g[ok],minlength=bins*4).reshape(-1,2)
            wt=counts2.min(1)
            if wt.sum()==0:continue
            av=[]
            for j in [0,1]:
                sel=ok&(g==j)&(wt[h]>0)
                v=wt[h[sel]]/counts2[h[sel],j]
                hit=f[sel]
                cpm=np.average(hit/d[sel,None]*1e6,axis=0,weights=v)
                raw=hit.sum(0).astype(int);both=sum((hit[:,0]>0)&(hit[:,2]>0))
                av.append((int(sel.sum()),raw,cpm,both))
            r,s=av
            for i,y in enumerate(gl.targets):
                obs.append([key,bins,rs,wt.sum(),r[0],s[0],y,r[1][i],s[1][i],r[2][i],s[2][i],s[2][i]/r[2][i]if r[2][i]else np.nan,r[3],s[3]])
    save(out,'tags','region feature fold min_drop max_drop male female sexfold extreme assignments',tag)
    save(out,'covary','region gatref gjref cohort n spearman pearson',cc)
    save(out,'cross','model method feature fold min_drop max_drop',transfer)
    save(out,'astro','gate bins reactive weight wt_cells ko_cells gene wt_umi ko_umi wt_cpm ko_cpm ratio double_wt double_ko',obs)
if __name__=='__main__':run(Path(sys.argv[1]))
