"""Common presynaptic pulse IDs, distinct excitatory targets.
No postsynaptic pairing based on the sign or size of responses."""
import sys
import itertools
from collections import defaultdict, Counter
import numpy as np
from transfer import read,write


def run(path):
    x,i,g,complete,direct,stable=read(path)
    out=[];counts=[]
    for choice,mask in [('stable',stable),('complete',complete)]:
        shared=defaultdict(list)
        for k in np.flatnonzero(mask&(i[:,7]=='PV-ex')):
            shared[tuple(x[k,:,3].astype(int))].append(k)
        both=defaultdict(list)
        for ids,kk in shared.items():
            for a,b in itertools.combinations(sorted(kk,key=lambda j:int(i[j,0])),2):
                assert i[a,1]==i[b,1] and i[a,3]==i[b,3] and i[a,5]==i[b,5] and i[a,2]!=i[b,2]
                assert i[a,10]==i[b,10]
                assert np.array_equal(x[a,:,9],x[b,:,9])
                both[tuple(i[a,[3,1,0]])+(i[b,0],i[a,10])].append((ids[0],a,b))
        for name,val in [('response',g['response']),('alternative',g['fit']),('noise',g['noise']),('corrected',g['response']-g['noise'])]:
            for measure,z in [('deficit',val[:,8]-val[:,0]),('initial',val[:,0]),('return',val[:,8]),
                              ('late',(val[:,9:]-val[:,1:4]).mean(1)),('window',val[:,8]-val[:,0]-(val[:,9:]-val[:,1:4]).mean(1))]:
                for label in ('250','short','all'):
                    samples=defaultdict(lambda:defaultdict(list));trials=0;sources=set();twins=set()
                    for (pre,cell,a,b,delay),vv in both.items():
                        if label=='250' and delay!='250':continue
                        if label=='short' and int(delay)>500:continue
                        if len(vv)<4:continue
                        # Alternating pulse IDs split repetitions within pair and nominal gap.
                        r=np.array([[z[k],z[j]] for _,k,j in sorted(vv)])
                        if not np.isfinite(r).all():continue
                        h=r[::2].mean(0);w=r[1::2].mean(0)
                        train=h[0]-h[1];test=w[0]-w[1]
                        samples[pre][cell].append([abs(train),abs(test),train*test,float(train*test>0),
                                                  np.sign(train)*test,abs(np.diff(r.mean(0))[0])])
                        sources.add((pre,cell));twins.add((a,b));trials+=len(vv)
                    if len(samples)==0:continue
                    a=np.stack([np.mean([np.mean(q,0) for q in rec.values()],0) for rec in samples.values()])
                    b=a.mean(0)
                    leave=(a[:,4].sum()-a[:,4])/(len(a)-1) if len(a)>1 else [float('nan')]
                    out.append([choice,name,measure,label,len(a),len(sources),len(twins),trials,*map(float,b),
                                int((a[:,4]>0).sum()),float(min(leave)),float(max(leave))])
        for gap in (125,250,500,1000,2000,4000):
            ids=[p for p in both if p[4]==str(gap)]
            counts.append([choice,gap,len(ids),sum(len(both[p])>=4 for p in ids),len(set(p[0] for p in ids if len(both[p])>=4))])
    write('divergence','filter metric contrast gap prefixes cells pair_of_pairs pair_trials train_abs test_abs product_mV2 agreement oriented_test_mV mean_abs_all positive_prefixes omit_min omit_max',out)
    write('divergence_coverage','filter gap_ms pair_of_pairs four_trials prefixes',counts)


if __name__=='__main__':run(sys.argv[1])
