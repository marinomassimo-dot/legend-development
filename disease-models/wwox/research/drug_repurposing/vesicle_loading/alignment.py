"""Sensitivity of detected mean waveforms to asynchronous release. Toy signals only."""
from models import *
def measure(raw,filt,window):
    _,amp,index=detect(raw,filt,window=window,times=True)
    if not len(index):return np.zeros(11)
    i,j=np.divmod(index,raw.shape[1])
    ref=raw[i[:,None],j[:,None]+np.arange(-12,-2)].mean(1)
    peak=j+raw[i[:,None],j[:,None]+np.arange(-1,3)].argmax(1)-1
    wave=raw[i[:,None],peak[:,None]+np.arange(-2,12)].mean(0)-ref.mean()
    assert abs(wave[2]-amp.mean())<1.e-7
    # Inset averages could equally weight cell averages instead of all events.
    bins=np.bincount(i,minlength=len(raw));w=1/bins[i]
    cell=np.average(raw[i[:,None],peak[:,None]+np.arange(-2,12)]-ref[:,None],axis=0,weights=w)
    return np.r_[metric(amp,*raw.shape),np.trapezoid(wave),cell[2],np.trapezoid(cell),np.count_nonzero(bins)]
def trial(i,sat,seed):
    rng=np.random.default_rng(57670000+1000*i+seed)
    g=generate(settings[i],12,3800000+1000*i+seed)
    hit,q,e,off,ves,u,gain,white=g
    idx=np.flatnonzero(hit.ravel())
    bins=hit.shape[1]
    h,band=kernel(bins)
    w=np.fft.rfft(white,axis=1)
    inhibit=lambda v:v*(1+50/sat)/(1+v/sat) if sat else v
    def delayed(amount,extra,spread):
        # Split each packet independently over a one-sided uniform jitter including zero.
        k=off;values=ves
        if extra:
            new=rng.poisson(np.bincount(off)*(1/amount-1))
            k=np.r_[off,np.repeat(np.arange(len(new)),new)]
            values=np.r_[ves,rng.gamma(6,1/6,new.sum())]
        dx=rng.integers(0,spread+1,len(k))
        positions=k*(spread+1)+dx
        lut,v=np.unique(positions,return_inverse=True)
        a,b=np.divmod(lut,spread+1)
        strength=amount*gain[a]*np.bincount(v,weights=values)
        x=idx[a]//bins*bins+(idx[a]%bins+b)%bins
        signals=inhibit(strength)
        physical=signals.sum()/inhibit(gain*q).sum()
        if amount==1 and not sat:assert abs(physical-1)<1.e-8
        trace=np.bincount(x,weights=signals,minlength=hit.size).reshape(hit.shape)
        ff=np.fft.rfft(trace,axis=1)*h+w
        return np.fft.irfft(ff,axis=1),np.fft.irfft(ff*band,axis=1),physical
    def stream():
        yield 'control',1,0,*signals(g,sat=sat),1
        for mode in ('target','cargo','sites','drop'):
            if mode=='sites' and settings[i][1]==1:continue
            if mode=='target' and not sat:continue
            for f in (.2,.3,.4,.45,.5,.6):
                if mode=='drop' and f not in (.2,.4,.6):continue
                if mode=='sites':a=np.bincount(off,weights=ves*(u<f),minlength=len(q))
                elif mode=='drop':a=q*(e<f)
                elif mode=='cargo':a=q*f
                else:a=q
                physical=inhibit(gain*a).sum()/inhibit(gain*q).sum()*(f if mode=='target' else 1)
                yield mode,f,0,*signals(g,mode,f,sat),physical
        for spread in (2,4,8,16,32):
            yield 'jitter',1,spread,*delayed(1,False,spread)
            for f in (.48,.65,.84):
                yield 'jitter_cargo',f,spread,*delayed(f,False,spread)
                yield 'jitter_extra',f,spread,*delayed(f,True,spread)
    for mode,f,spread,raw,flt,total in stream():
        for win in (5,2,10):
            yield [seed,mode,f,spread,win,total,*measure(raw,flt,win)]
if __name__=='__main__':
    path=Path(sys.argv[1]);n=int(sys.argv[2])
    out=path/('alignment_%d'%n);out.mkdir(exist_ok=True)
    t0=time.monotonic()
    for k,((i,sat),m) in enumerate(select(path)):
        name=out/f'{i}_{sat}.tsv'
        if name.exists():continue
        save(name,'seed mode f spread isolation physical rate mean q10 q25 q50 q75 q90 area cell_peak cell_area ncells',
            (row for seed in range(n) for row in trial(i,sat,seed)))
        print(k+1,i,sat,round(time.monotonic()-t0,1),flush=True)
