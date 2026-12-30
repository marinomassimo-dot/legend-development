"""Public mouse reference. Independent per-unit rotations over 5 successive trials,
conditioned on power and nominal pulse order. Run coincide291.py CACHE OUT on the two visual288 caches.
"""
import numpy as np
from flash288 import metadata,validity,window,cohort,Path,sys,dump
from pop289 import PANELS
from tag288 import classify
from collections import defaultdict
def bins(length):
    return {'pre':(-5.25,-4.75),'leading':(-.25,.25),'onset':(.25,.75),
            'mid':(1.25,1.75),'common':(2.25,2.75),'trailing':(length-.25,length+.25),
            'after':(length+.25,length+.75),'far':(13.25,13.75)}
def session(cache,row):
    f,p,t,c,t10,states=metadata(cache,row)
    lab=classify(f,p,t10,0)
    line=row['genotype'].split('-')[0];sid=row['id']
    pool=np.flatnonzero(p['valid_data'])
    spikes={i:f[f'u{i}'] for i in pool}
    f.close()
    out=[];tot=defaultdict(lambda:np.zeros(6))
    for length in (2.5,5,10):
        test=p['tag_stimulus_name']=='fast_pulses' if length==2.5 else (p['tag_stimulus_name']=='pulse')&(abs(p['tag_duration']-length*.001)<1e-5)
        for probe in np.unique(p['probe_id'][pool]):
            ix=pool[p['probe_id'][pool]==probe]
            if len(ix)<2:continue
            base=p['tag_start_time'][test]
            use=validity(p,base-.01,base+(1 if length==2.5 else .02),probe,p['group_name'][ix[0]])
            level=p['tag_level'][test]
            # Keep complete groups. Never match different pulse positions.
            sets=[x[:len(x)//5*5].reshape(-1,5) for x in [base[use&(level==q)]for q in sorted(set(level))]]
            u=np.vstack(sets)
            if not u.size:continue
            if length==2.5:u=np.vstack([u+.1*k for k in range(10)])
            a=np.array(list(bins(length).values()))*.001
            tm=(u[:,:,None,None]+a).ravel()
            y=np.stack([np.diff(np.searchsorted(spikes[i],tm).reshape(*u.shape,len(a),2),axis=-1)[...,0]>0 for i in ix])
            for sel,ok in [('all',np.ones(len(ix),bool)),('others',~lab['main'][ix]),('paired',lab['paired'][ix])]:
                n=ok.sum()
                if n<2:continue
                q=y[ok].astype(np.int64)
                count=q.sum(0)
                hit=(count*(count-1)).sum((0,1))/2
                # Ordered pairs of different trials, same two distinct units.
                m=q.sum(2);z=m.sum(0)
                shuffle=((z*z-(m*m).sum(0)).sum(0)/2-hit)/4
                opp=n*(n-1)/2*u.size
                assert (shuffle>=0).all() and (shuffle<=opp).all()
                for j,b in enumerate(bins(length)):
                    tot[sel,length,b]+=np.array([opp,hit[j],shuffle[j],1,n*u.size,count[:,:,j].sum()])
    for (sel,length,b),z in sorted(tot.items()):
        n,h,r,count,den,x=z
        out.append([sid,line,sel,length,b,int(n),int(h),r,int(count),x/den,h/n*1e6,r/n*1e6,(h-r)/n*1e6])
    return out
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:]);allrows=[]
    for j,key in enumerate(PANELS):
        for row in cohort(cache,key):
            allrows.extend([[j+1]+a for a in session(cache,row)])
    dump(out/'coincide291.tsv','panel session line screen width bin opp observed expected probes marginal hits_pm null_pm excess_pm',allrows)
