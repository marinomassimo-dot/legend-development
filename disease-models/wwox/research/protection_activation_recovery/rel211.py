"""Are spontaneous between-organoid levels and within-organoid contrasts repeatable?
python3 rel211.py CACHE OUTPUT. Uses the pinned archive in neuro210.
"""
from neuro210 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def mm(v,T,ws,ids):return mid(stats(v,T,ws,sorted(ids)),ids)[:,0]
def paired(x,y):
    return int(np.sum((x==y)&(x!=0))),int(np.sum((x==-y)&(x!=0))),int(np.sum((x==0)|(y==0)))
def check(h):
    x,y,z=h.T
    eq=(x==y)&(x==z)
    neg=int(sum(eq&(x<0)));pos=int(sum(eq&(x>0)))
    expect=sum(np.prod(np.sum(h==k,axis=0))for k in [-1,1])/len(h)**2
    return neg,pos,expect
def calc(tab):
    q=np.array(tab)
    groups=sorted(set(q[:,0]))
    assert len(groups)*3==len(q)
    def three(j):return q[:,j].reshape(-1,3)
    level=three(7);f=three(8);diff=three(9)
    s=np.sign(diff)
    a=check(s)
    v=three(1)[:,0]
    ag=np.array([np.median(diff[v==i],axis=0)for i in np.unique(v)])
    loo=[check(s[v!=i])for i in np.unique(v)]
    adj=[n+p-exp for n,p,exp in loo]
    return [len(groups),len(ag),rho(level[:,0],level[:,1]),rho(level[:,0],level[:,2]),rho(f[:,0],f[:,1]),rho(f[:,0],f[:,2]),rho(diff[:,0],diff[:,1]),rho(diff[:,0],diff[:,2]),*paired(s[:,0],s[:,1]),*paired(s[:,0],s[:,2]),*a,*check(np.sign(ag)),min(adj),max(adj)]
def compute(d,out):
    summary=[];values=[];traces=list(load(d))
    windows=[2,5,10,20,50]
    for i,source,T,v in traces:
        if T<1800:continue
        sub=[part(v,j*300,(j+1)*300)for j in range(6)]
        for hz in [.01,.1,.5]:
            ids=set.intersection(*[eligibility(x,300*hz)for x in sub])
            if len(ids)<2:continue
            cnt=lambda v,active:sum(len(v[j])for j in (ids if active else range(8)))
            ws=np.array(windows)*.001
            for j in range(3):
                x,y=sub[2*j:2*j+2];u=part(v,j*600,j*600+600)
                fv=mm(x,300,ws,ids);sv=mm(y,300,ws,ids);cv=mm(u,600,ws,ids)
                for restricted in [0,1]:
                    sign=np.sign(cnt(y,restricted)-cnt(x,restricted))
                    for r,m in enumerate(windows):
                        values.append([i,source,hz,m,restricted,j+1,len(ids),cv[r],cnt(u,restricted)/600,sign*(sv[r]-fv[r]),fv[r],sv[r],cnt(x,restricted),cnt(y,restricted)])
    for hz in [.01,.1,.5]:
        for m in windows:
            for restricted in [0,1]:
                sub=[t for t in values if t[2:5]==[hz,m,restricted]]
                summary.append([hz,m,restricted,*calc(sub)])
    save(out,'metrics','record source hz ms common period channels sttc rate signed sttc_early sttc_late early_n late_n',values)
    save(out,'stability','hz ms common n sources rho_sttc12 rho_sttc13 rho_rate12 rho_rate13 rho_delta12 rho_delta13 same12 opposite12 tied12 same13 opposite13 tied13 always_lower always_higher expected lowersrc highersrc expsrc min_excess_drop max_excess_drop',summary)
if __name__=='__main__':compute(Path(sys.argv[1]),Path(sys.argv[2]))
