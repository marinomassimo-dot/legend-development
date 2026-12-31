"""Public M1 CACHE SCRATCH OUT. Depends on excursion374.py prepared products."""
from work373 import *
detectors=['cross','local20','local40','local10']
def source(m,q):
    a=rows(m,q)
    z=[r for r in a if r['group']=='Pvalb']
    for r in z:
        j=r['asset']+'.json'
        y=json.loads((q/'wavecache374'/j).read_text())
        assert y['digest']==json.loads((m/'post'/j).read_text())['digest']
        r['obs']={int(p):np.array([t['0'],t['500']])for p,t in y['records'].items()}
    assert len(z)==245
    return z
def grids(r,l,h,k):
    s=r['obs']
    th=min((i for i in s if s[i][0,k]>0),default=100000)
    return [h,int(round(h*165/r['r']/20))*20,h+th-100]
def sample(a,l,h,k):
    low=[];zz=[];ms=[];late=[];amps=[]
    for r in a:
        if l not in r['obs']:continue
        hi=grids(r,l,h,k)
        low.append(float(r['obs'][l][0,k]>0))
        zz.append([np.log2(r['r']),r['age']/30,r['layer']=='5',r['v']/5,r['sag']])
        ms.append(r['mouse'])
        late.append([r['obs'][j][1,k] if j in r['obs']and j>l else np.nan for j in hi])
        amps.append(hi)
    return map(np.asarray,(low,zz,ms,late,amps))
def slope(e,y,x,wt=None):
    if wt is None:wt=np.ones(len(e))
    if not ((wt@e)>0 and (wt@(1-e))>0):return np.nan
    w=np.sqrt(wt)
    a=np.column_stack([e,np.ones(len(e)),x])
    b,_,rank,_=np.linalg.lstsq(a*w[:,None],y*w,rcond=None)
    return b[0] if rank==a.shape[1]else np.nan
def process(z,out):
    cross=[];tr=[];reg=[]
    for prep in ('room','warm'):
        a=[r for r in z if r['prep']==prep]
        for lo,hi in [(100,600),(60,500),(140,800)]:
            for k,det in enumerate(detectors):
                e,x,ms,b,p=sample(a,lo,hi,k)
                for rule in (1,3):
                    for tag,r in [('available',np.ones(len(e),bool)),('common',np.all(np.isfinite(b),axis=1))]:
                        for j,scale in enumerate(('fixed','resistance','activation')):
                            use=r&np.isfinite(b[:,j])
                            if not use.any():continue
                            f=e[use]==1;y=b[use,j]>=rule
                            xc=x[use]
                            xx=xc if prep=='room'else xc[:,:1]
                            values=[]
                            for nx in (0,1,5):
                                values.append(slope(f,y,xx[:,:nx]) if prep=='room' or not nx else np.nan)
                            cross.append([prep,lo,hi,det,rule,tag,scale,len(a),sum(use),len(set(ms[use])),np.median(p[use,j]),sum(f),sum(f&y),sum(~f),sum(~f&y),*values])
                            if lo==100 and prep=='room'and k!=3 and rule==3:
                                mice,sub=np.unique(ms[use],return_inverse=True)
                                rng=np.random.default_rng(374)
                                weights=rng.multinomial(len(mice),np.ones(len(mice))/len(mice),size=2000)[:,sub]
                                for nx in (0,1,5):
                                    vals=np.array([slope(f,y,xc[:,:nx],w) for w in weights])
                                    reg.append([prep,lo,hi,det,rule,tag,scale,nx,sum(np.isfinite(vals)),*np.nanquantile(vals,[.025,.50,.975])])
        for lo in sorted(set(GRID+[640])):
            ok=[r for r in a if lo in r['obs']]
            if not ok:continue
            for window in (0,1):
                for k,det in enumerate(detectors[1:],1):
                    for req in (1,3):
                        x=np.array([r['obs'][lo][window] for r in ok])
                        ref=x[:,0]>=req
                        alt=x[:,k]>=req
                        tr.append([prep,lo,window*500,det,req,len(ok),len(set(r['mouse'] for r in ok)),sum(ref),sum(alt),sum(alt&~ref),sum(ref&~alt),sum(alt&ref),np.mean(x[:,0]),np.mean(x[:,k]),np.median(x[:,4]),np.median(x[:,5])])
    dump(out/'range374.tsv','prep lo hi detector required population scale n n_possible mice median_command early_yes early_yes_late early_no early_no_late rd rd_r rd_adjusted',cross)
    dump(out/'traces374.tsv','prep command start_ms detector required n mice fixed positive recovered missed overlap fixed_count alt_count median_prominence median_slope',tr)
    dump(out/'fit374.tsv','prep lo hi detector required population scale covariates valid p025 median p975',reg)
if __name__=='__main__':process(source(*map(Path,sys.argv[1:3])),Path(sys.argv[3]))
