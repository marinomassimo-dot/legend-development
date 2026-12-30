"""Charge versus peak with compensating exocytosis. Not an energy or WWOX parameter fit."""
from models import *
from collections import defaultdict
def display(a):
    x=detect(*a,times=True)
    return summary(x,a[0].shape)
def evaluate(i,sat,n_rep):
    rows=[]
    for seed in range(n_rep):
        rng=np.random.default_rng(20270000+1000*i+seed)
        g=generate(settings[i],12,4800000+1000*i+seed)
        hit,q,e,off,ves,u,gain,white=g
        idx=np.flatnonzero(hit.ravel())
        bins=hit.shape[1]
        h,band=kernel(bins)
        w=np.fft.rfft(white,axis=1)
        ref=gain*q
        t=np.fft.irfft(h)
        norm=t[:14].sum()
        limit=lambda x:x*(1+50/sat)/(1+x/sat) if sat else x
        baseline=limit(ref)
        # Compare signal at the detector and true contribution in a trigger-aligned event.
        base=display(signals(g,sat=sat))
        rows.append([seed,1,'control',1,1,1,1,1,1,1,*base])
        for a in [.84,.65,.48]:
            # Each original fusion has the same chance to contribute extra packets.
            # Poisson extras change only expected amount, not the original fusions.
            count=np.bincount(off)
            extra=rng.poisson(count*(1/a-1))
            amount=rng.gamma(extra*6,1/6)
            # Delay extra packet as one local cluster per trigger.
            for mode in ('lower','sync','extra4','extra16','split4','split16','gap16'):
                if mode=='lower':add=0
                else:add=1
                val=ref*a
                bonus=a*gain*amount*add
                jitter=16 if '16' in mode else 4 if '4' in mode else 0
                # split displaces a subset of the original output too.
                if mode.startswith('split'):
                    late=rng.random(len(ves))<.5
                    move=np.bincount(off,weights=ves*late,minlength=len(q))*gain*a
                    val=val-move
                    bonus=bonus+move
                dt=np.full(len(q),16) if mode=='gap16' else rng.integers(1,jitter+1,len(q)) if jitter else np.zeros(len(q),int)
                # Same-site saturation in the same time bin, recovery between separated packets.
                if not jitter:
                    val=val+bonus
                    bonus=bonus*0
                A=limit(np.maximum(val,0))
                B=limit(bonus)
                event=idx//bins*bins+(idx%bins+dt)%bins
                trace=np.bincount(idx,weights=A,minlength=hit.size)+np.bincount(event,weights=B,minlength=hit.size)
                freq=np.fft.rfft(trace.reshape(hit.shape),axis=1)*h+w
                raw=np.fft.irfft(freq,axis=1)
                filtered=np.fft.irfft(freq*band,axis=1)
                m=display((raw,filtered))
                # Analytic event-aligned mean. Long record charge counts beyond-trigger output.
                K=np.bincount(dt,weights=B,minlength=17);K[0]+=A.sum()
                wave=np.convolve(K,t[:64])/baseline.sum()
                rows.append([seed,a,mode,(len(ves)+add*extra.sum())/len(ves),(val+bonus).sum()/ref.sum(),
                             wave.max(),wave[:10].sum()/t[:10].sum(),wave[:14].sum()/norm,
                             wave[:24].sum()/t[:24].sum(),K.sum()/baseline.sum(),*m])
    return rows
head='seed cargo mode fusions delivered peak area10 area14 area24 area_full rate mean q10 q25 q50 q75 q90 reciprocal'
def execute(path,n):
    t0=time.monotonic()
    sub=path/('counter_%d'%n);sub.mkdir(exist_ok=True)
    allsets=select(path)
    for k,((i,sat),m) in enumerate(allsets):
        dst=sub/f'{i}_{sat}.tsv'
        if dst.exists():continue
        rows=evaluate(i,sat,n)
        save(dst,head,rows)
        print(k+1,len(allsets),i,sat,round(time.monotonic()-t0,1),flush=True)
def summarize(path,n):
    sub=path/('counter_%d'%n)
    out=[];audit=[]
    for (i,sat),m in select(path):
        dst=sub/f'{i}_{sat}.tsv'
        groups=defaultdict(list)
        for row in list(csv.reader(open(dst),delimiter='\t'))[1:]:
            groups[row[1],row[2]].append(list(map(float,row[3:])))
        base=np.array(groups.pop(('1','control')))
        assert base.shape==(n,15)
        audit.append([i,sat,digest(dst),len(groups),len(base)])
        for (f,mode),r in groups.items():
            a=np.array(r)
            assert a.shape==base.shape
            assert np.all(a[:,7]>0)
            out.append([i,sat,f,mode,*np.mean(a,axis=0)/np.mean(base,axis=0),*np.quantile(a[:,8]/base[:,8],[.05,.95])])
    save('compensated.tsv','id sat cargo mode '+' '.join(head.split()[3:])+' visible_mean_p05 visible_mean_p95',out)
    save('compensated_audit.tsv','id sat sha256 comparisons replicates',audit)
    rows=[]
    for sat,f,mode in itertools.product((0,100),['0.84','0.65','0.48'],dict.fromkeys(v[3] for v in out)):
        vals=np.array([v[4:] for v in out if v[1]==sat and v[2]==f and v[3]==mode])
        for j,g in enumerate(head.split()[3:]):
            a=vals[:,j]
            rows.append([sat,f,mode,g,len(a),min(a),np.median(a),max(a)])
    save('counter_ranges.tsv','sat cargo mode measure settings min median max',rows)
if __name__=='__main__':
    path=Path(sys.argv[1]);n=int(sys.argv[2])
    execute(path,n)
    summarize(path,n)
