"""Event-pair coincidences, distinct from nearest-event STTC.
Exact conditional expectation for independent uniform timing inside fixed bins.
Use integer microseconds for comparisons at round boundaries. Spike arrays from
Itatani & Zavaglia, DOI 10.5281/zenodo.22755004. python3 tally212.py CACHE OUTPUT
"""
from neuro210 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
spans=np.array([0,100,1000,2000,5000,10000])
def count(x,y):
    # x, y sorted. All pairs at or inside the window.
    return np.array([int((y.searchsorted(x+w,side='right')-y.searchsorted(x-w,side='left')).sum())for w in spans])
def expected(ns,ms,B):
    a=spans/B
    same=ns@ms
    across=ns[:-1]@ms[1:]+ms[:-1]@ns[1:]
    return same*(2*a-a**2)+across*a**2*.5
def matrices(v,T,ids,bins,shifts):
    ids=sorted(ids)
    u=[np.rint(a*1e6).astype(np.int64)for a in v]
    for b in bins:
        for shift in shifts:
            B=1000*b;start=shift*(B//2)
            stop=int(T*1e6)-start
            assert (stop-start)%B==0 and B>max(spans)
            x=[a[(a>=start)&(a<stop)]-start for a in u]
            ns={i:np.bincount(x[i]//B,minlength=(stop-start)//B).astype(float)for i in ids}
            obs=[];expect=[];scale=[]
            for i,j in combinations(ids,2):
                obs.append(count(x[i],x[j]))
                expect.append(expected(ns[i],ns[j],B))
                scale.append(np.sqrt(len(x[i])*len(x[j]))/1000)
            yield b,shift,np.array(obs),np.array(expect),np.array(scale)
def result(v,T,ids,bins,shifts):
    for b,h,a,e,sc in matrices(v,T,ids,bins,shifts):
        d=(a-e)/sc[:,None]
        for j,t in enumerate(spans):
            lo=[0,1] if j>1 else [0]
            for cut in lo:
                z=0 if not cut else 1
                same=a[:,j]-(a[:,z]if cut else 0);ref=e[:,j]-(e[:,z]if cut else 0)
                val=d[:,j]-(d[:,z]if cut else 0)
                yield [b,h,t,cut,len(val),int(same.sum()),ref.sum(),np.median(val),val.mean(),np.mean(val>0),val.max()]
def reference(d,out):
    allruns=[];summ=[];repeat=[]
    for i,src,T,whole in load(d):
        if T<600:continue
        x=part(whole,0,600)
        ids=eligibility(x,60)
        if len(ids)<2:continue
        for line in result(x,600,ids,[20,50,200,1000],[0,1]):allruns.append([i,src,*line])
        if T<1800:continue
        six=[part(whole,a*300,(a+1)*300)for a in range(6)]
        idx=set.intersection(*[eligibility(g,30)for g in six])
        if len(idx)<2:continue
        for j,seg in enumerate(six):
            for line in result(seg,300,idx,[50],[0]):
                if line[2]in [1000,2000,10000]:
                    repeat.append([i,src,j+1,sum(map(len,seg)),line[2],line[3],line[7]])
    save(out,'allpairs','record source bin_ms shifted range_us exc100 pairs matches predicted median_excess mean_excess positive_fraction max_excess',allruns)
    save(out,'repeat','record source segment total_spikes range_us exc100 median_excess',repeat)
    for k in sorted(set(tuple(r[2:6])for r in allruns)):
        z=np.array([r for r in allruns if tuple(r[2:6])==k])
        med=np.median(z[:,9])
        forgrp=np.array([np.median(z[z[:,1]==s,9])for s in np.unique(z[:,1])])
        summ.append([*k,len(z),sum(z[:,7]),sum(z[:,8]),med,np.median(z[:,10]),sum(z[:,9]>0),len(forgrp),sum(forgrp>0),np.median(forgrp),np.median(z[:,11])])
    save(out,'bins','bin_ms shifted range_us exc100 n obs pred median_excess median_of_means positive nsrc positive_source medsrc fraction',summ)
    rep=[]
    for t in (1000,2000,10000):
        for exc in (0,1):
            z=np.array([r for r in repeat if r[4:6]==[t,exc]])
            W=z[:,-1].reshape(-1,6);D=z[:,3].reshape(-1,6)
            delta=np.sign(D[:,1::2]-D[:,::2])*(W[:,1::2]-W[:,::2])
            neg=(delta<0).sum(axis=0);pos=(delta>0).sum(axis=0)
            exp=(np.prod(neg)+np.prod(pos))/len(W)**2
            rep.append([t,exc,len(W),*neg,sum(np.all(delta<0,axis=1)),sum(np.all(delta>0,axis=1)),exp,rho(delta[:,0],delta[:,1]),rho(delta[:,0],delta[:,2])])
    save(out,'consistent','range_us exc100 n neg1 neg2 neg3 always_lower always_higher expected rho12 rho13',rep)
if __name__=='__main__':reference(Path(sys.argv[1]),Path(sys.argv[2]))
