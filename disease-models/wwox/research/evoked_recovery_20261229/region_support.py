"""Common-support and denominator tests after observing the apparent CA1 signal."""
from region import np,sys,nu,Path,tab,classes,csv,labels
def main(z,out):
    d=np.load(z)
    a,ko=d['counts'],d['ko']
    idx={s:j for j,s in enumerate(d['genes'].tolist())}
    u=a.sum(0)
    hits=lambda names:(a[[idx[x] for x in names]]>0).astype(int)
    i,e=hits(nu.I),hits(nu.E)
    init=(e.sum(0)>=2)&(i.sum(0)<2)
    exact=np.array([1,2,4,8])@e
    early=hits(['DCX','SOX11']).sum(0)>0
    q=np.floor(2*np.log2(u)).astype(int)
    M=list(csv.DictReader((out/'markers.tsv').open(),delimiter='\t'))
    marks={g:[r['symbol'] for r in M if r['class']==g] for g in classes}
    j=idx['SLC38A2']
    rows=[]
    for size in [10,20,40]:
        score=labels(a,idx,marks,size)
        peak=score.max(0)
        win=(peak>=2)&(peak>np.sort(score,axis=0)[-2])&init
        for minimum in [0,5000]:
            for mode in ('broad','exact'):
                key=q*2+early
                if mode=='exact':key=key*16+exact
                for regs in (['ca1'],['dg'],['ca1','dg']):
                    arm=np.full(len(ko),-1)
                    for k,g in enumerate(regs):
                        r=win&(u>=minimum)&(peak==score[classes.index(g)])
                        arm[r]=2*k+1-ko[r].astype(int)
                    sub=np.flatnonzero(arm>=0)
                    groups=2*len(regs)
                    col=arm[sub]
                    ix=key[sub]
                    x=a[j,sub]
                    def weights(drop=-1):
                        keep=np.arange(len(sub))!=drop
                        count=np.bincount((groups*ix+col)[keep],minlength=groups*(ix.max()+1)).reshape(-1,groups)
                        w=count.min(1)[ix]/np.maximum(count[ix,col],1)*keep
                        return w*(col==np.arange(groups)[:,None])
                    w=weights()
                    n=int(np.rint(w[0].sum()))
                    if not n:continue
                    active=w.sum(0)>0
                    y=a[:,sub[active]].astype(float)
                    ww=w[:,active]/n
                    mu=ww@(y*1e6/u[sub[active]]).T
                    det=ww@(y>0).T
                    def effects(table):
                        f=np.divide(table[0],table[1],out=np.full_like(table[1],np.nan),where=table[1]>0)
                        if groups==4:f=np.divide(f*table[3],table[2],out=np.full_like(f,np.nan),where=table[2]>0)
                        return f
                    full=effects(mu)
                    missing=[]
                    for om in np.flatnonzero(active&(x>0)):
                        t=weights(om)
                        if t.sum()>0:missing.append(effects(t@(x*1e6/u[sub])))
                    val=full[j]
                    if not missing:missing=[np.nan]
                    candidates=[]
                    for cols in (np.arange(1,groups,2),np.arange(groups)):
                        sel=np.isfinite(full)
                        for b in (mu,det):
                            for c in cols:sel&=(b[c]>=b[c,j]/2**.5)&(b[c]<=b[c,j]*2**.5)
                        sel[j]=False
                        candidates.extend([sel.sum(),(sel&(full<=val)).sum()])
                    rows.append([size,minimum,mode,'/'.join(regs),n,val,np.min(missing),np.max(missing),*candidates])
    tab(out/'region_support.tsv','panel minimum gate regions weight ratio positive_omit_low positive_omit_high ctrl_pool ctrl_low all_pool all_low',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
