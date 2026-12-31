"""Crossed waveform analysis by preparation. Same threshold even when support changes."""
from flags import *
from describe import summary, read
from collections import defaultdict
def roll(a,t):
    # shift left by a small number of samples, no wrap-around contamination inside scoring windows
    ix=np.arange(a.shape[-1])+np.rint(t/.2).astype(int)[...,None]
    return np.take_along_axis(a,np.clip(ix,0,a.shape[-1]-1),axis=-1)
def measures(x,y,th):
    out={}
    for sign,key in [(1,'pos'),(-1,'neg')]:
        w=windows(calls(sign*x),calls(sign*y))
        for k,r in w.items():
            n=(r>th[None,:,None]).sum(axis=-1)
            out[key,k]=np.minimum(n,1) if k in ('first','last','recover') else n
        for w in ['gap','far']:out[key,w+'_adj']=out[key,w]-out[key,'base']
        out[key,'relapse']=out[key,'recover']-out[key,'first']
        out[key,'return']=out[key,'recover']-out[key,'last']
    return out
def metrics(a,b,sd,align,l,w):
    if align:
        lag=np.nan_to_num(l)
        idx=lambda j:np.concatenate([lag[:,:,j]]*2,axis=1)
        first,eighth,probe=roll(a,idx(0)),roll(a,idx(7)),roll(b,idx(8))
        split=seg(120,120).start
        a=np.concatenate([first[:,:,:split],eighth[:,:,split:]],axis=-1);b=probe
    s,p,_=estimate(a,b,10)
    calls9=measures(s,p,4*sd)
    wave=marks(a,b)
    for k,j in [('gap','short'),('far','end'),('first','first'),('last','eighth'),('recover','probe'),('pseudo','pseudo')]:calls9['pA',k]=wave[j]
    calls9['pA','relapse']=wave['probe']-wave['first']
    calls9['pA','return']=wave['probe']-wave['eighth']
    for (mode,win),v in calls9.items():
        means=contrasts(v[w].mean(axis=0))
        yield dict(mode=mode,window=win,**{k:round(u,7)for k,u in zip(names,means)})
def run(out):
    data=[];groups=defaultdict(list)
    for _,r in selected():
        for key,pulse,flags,l,ok,quality,q,x,y in subsets(r):
            if key['primary']!=1:continue
            sd=estimate(x,y,10)[2]
            strict=ok&(quality if key['hold']==-55 else True)
            assert key['A_leads'] in (0,len(ok))
            for name,w,align in [('all',np.ones_like(ok),False),('strict',strict,False),('align',strict,True)]:
                if w.sum()<3:continue
                for m in metrics(x,y,sd,align,l,w):
                    row=dict(**key,retained=int(w.sum()),condition=name,**m)
                    data.append(row)
                    order='A_first'if key['A_leads'] else 'B_first'
                    for o in ['all',order]:
                        for col in ['AX','BX','AY','BY','driver','cross']:
                            groups[key['hold'],name,o,m['mode'],m['window'],col].append(m[col])
    dump(out/'route.tsv',data)
    dump(out/'route_summary.tsv',[dict(hold=h,condition=c,order=o,mode=m,window=w,route=r,**summary(x))for (h,c,o,m,w,r),x in groups.items()])
    known={(r['pair'],r['hold'],r['sign'],r['window']):r for r in read(out/'detections.tsv')if r['primary']=='1' and r['k']=='10' and r['h']=='4'}
    for r in data:
        if r['condition']!='all'or r['mode']=='pA' or r['window']not in ('first','last','recover','base','gap','far'):continue
        row=known[str(r['pair']),str(r['hold']),'1'if r['mode']=='pos'else'-1',r['window']]
        assert all(abs(float(row[k])/r['n']-r[k])<1e-6 for k in names)
if __name__=='__main__':
    run(Path(sys.argv[1]))
