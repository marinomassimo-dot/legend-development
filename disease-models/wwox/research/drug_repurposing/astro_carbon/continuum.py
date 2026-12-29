"""Smooth settings. Each row represents a mathematical scenario only."""
from pathlib import Path
import time,sys
import numpy as np
from scipy.stats import qmc
from scipy.optimize import linprog
from dataclasses import replace
from network import Case,save
from repeat import periods
centers={'reference':(2.,2/3,.5),'carrier':(.25,2/3,.5),
         'carboxylase':(2.,.05,.5),'shared':(2.,.05,.025),'both':(.25,.05,.5)}
ranges={'respiration':(4.,10.),'coupling':(.7,1.),'sodium':(3.,5.),'snat':(0.,1.),
        'shunt':(0.,1.),'malic':(0.,1.),'dic':(.05,1.),'exchange':(.05,1.),
        'nitrogen':(1.,3.),'transfer':(.25,2.),'carbon':(0.,3.),'alanine':(0.,1.),
        'mut':(.025,.25),'spill':(0.,.2)}
axes=['mpc','pc','pcc']
optional=['active','glucose','reserve','quiet']
settings=qmc.Sobol(len(ranges)+len(axes)+len(optional),scramble=True,seed=12292026).random_base2(12)
def params(x,tag):
    kw={k:lo+(hi-lo)*x[i] for i,(k,(lo,hi)) in enumerate(ranges.items())}
    for v,z,q in zip(axes,centers[tag],x[len(ranges):]):kw[v]=z*(.5+q)
    activity,glucose,stock,quiet=x[-4:]
    return Case(**kw),6+4*activity,.5+glucose,stock,.1*quiet
fuels=['base','C7','C8','alanine','malate','citrate','AKG']
def assess(s):
    c,w,glucose,stock,quiet=s
    results=[]
    for fuel in fuels:
        cost,U,upper,A,y,b,k=periods(c,fuel,.15-quiet,.05,True,False)
        b[-4:-1]=[(0,0)]*3
        b[-1]=(w,w)
        for i in range(4):
            if i%2:b[i*len(k)+k.index('export')]=(.25+quiet,)*2
            b[i*len(k)+k.index('glucose')]=(0,glucose)
            if i<3:
                for j in range(3):
                    a=i*3+4*len(k)+j
                    b[a]=(0,b[a][1]*stock)
        sub=[]
        for scale in ([1.,.25] if fuel in ('C7','C8') else [1.]):
            entry=k.index('entry')
            for i in range(4):
                a=i*len(k)+entry
                b[a]=(0,b[a][1]*scale)
            q=linprog(0*cost,U,upper,A,y,b,method='highs-ds')
            if q.status==2:
                sub.append(False)
                continue
            if not q.success:raise RuntimeError(q.message)
            assert np.max(abs(A@q.x-y))<2e-6 and np.max(U@q.x-upper)<2e-6
            sub.append(True)
        assert not any(sub) or sub[0]
        results.extend(sub)
    assert not results[0] or all(results)
    return results
def produce(cache,tag):
    out=[]
    for chunk in range(8):
        path=cache/f'{tag}_{chunk}.npy'
        if not path.exists():
            a=np.array([assess(params(x,tag)) for x in settings[chunk*512:(chunk+1)*512]])
            np.save(path,a,allow_pickle=False)
            print(tag,chunk,round(time.monotonic()-start),flush=True)
        out.append(np.load(path,allow_pickle=False))
    return np.concatenate(out)
def tabulate(tag,a):
    base,h,hq,o,oq,ala,mal,cit,kg=a.T
    for arm,odd,even in [('matched',h,o),('low_C7',hq,o),('low_C8',h,oq),('both_low',hq,oq)]:
        for label,mask in [('all',np.ones(len(a),bool)),('less_input',settings[:,10]<.5),
                           ('more_input',settings[:,10]>=.5),('early',settings[:,-1]<.5),
                           ('distributed',settings[:,-1]>=.5)]:
            out=[base,odd,even,ala,mal,cit,kg,odd&~even,even&~odd,odd&even&~base,~odd&~even,
                 odd&~even&~ala,odd&~even&~ala&mal,~odd&~even&~ala&mal,~(odd|even|ala|mal|cit|kg)]
            yield [tag,arm,label,int(sum(mask)),*[int(sum(q&mask)) for q in out]]
if __name__=='__main__':
    cache=Path(sys.argv[1]);cache.mkdir(exist_ok=True)
    start=time.monotonic();rows=[]
    for tag in centers:
        rows.extend(tabulate(tag,produce(cache,tag)))
        save('continuum','setting access subset total background C7 C8 alanine malate citrate AKG C7_only_pair C8_only_pair both_new neither C7_only_trio C7_and_malate malate_only_four none',rows)
