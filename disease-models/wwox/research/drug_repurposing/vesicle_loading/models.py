"""Exploratory paired forward models under alternative detection and saturation assumptions."""
from visibility import *
def summary(z,shape):
    _,amp,index=z
    same=np.diff(index//shape[1])==0
    isi=np.diff(index)[same]*.001
    return np.r_[metric(amp,*shape),np.mean(1/isi) if len(isi) else 0]
def calibrate(out):
    rows=[]
    for i,p in enumerate(settings):
        g=generate(p,24,350000+i)
        for sat in (0,100):
            raw,flt=signals(g,sat=sat)
            m=summary(detect(raw,flt,times=True),raw.shape)
            m0=m[:7].copy();m0[0]=m[-1]
            rows.append([i,sat,*p,*m,*score(m0)])
    save(out/'calibration.tsv','id sat rate sites spread height noise hetero rate_obs mean q10 q25 q50 q75 q90 reciprocal amplitude isi_joint',rows)
def select(out):
    table=list(csv.DictReader(open(out/'calibration.tsv'),delimiter='\t'))
    used={}
    for s,h,sat,score in itertools.product((1,2,4,8),(0,.5),(0,100),('amplitude','isi_joint')):
        v=[r for r in table if float(r['sites'])==s and float(r['hetero'])==h and float(r['sat'])==sat]
        for r in sorted(v,key=lambda x:float(x[score]))[:2]:
            used.setdefault((int(r['id']),sat),[]).append(score)
    return list(used.items())
def evaluate(i,sat,n_rep,window):
    rows=[]
    for seed in range(n_rep):
        g=generate(settings[i],12,7400000+1000*i+seed)
        raw,flt=signals(g,sat=sat)
        opt=detect(raw,flt,window=window,times=True)
        a=summary(opt,raw.shape)
        # Paired counterfactuals share event times, noise and random numbers.
        base=[seed,'control',1.,'adaptive',*a]
        rows.append(base)
        for route in ['drop','sites','cargo']+(['target'] if sat else []):
            if route=='sites' and settings[i][1]==1:continue
            for j in range(4,19):
                f=j/20
                x,y=signals(g,route,f,sat)
                for name,cut in [('adaptive',None),('fixed',opt[0])]:
                    rows.append([seed,route,f,name,*summary(detect(x,y,fixed=cut,window=window,times=True),x.shape)])
    return rows
if __name__=='__main__':
    out=Path(sys.argv[1])
    if sys.argv[2]=='calibrate':calibrate(out)
    else:
        n=int(sys.argv[2]);w=int(sys.argv[3])
        start=time.monotonic()
        selected=select(out)
        sub=out/('response_%d_%d'%(n,w));sub.mkdir(exist_ok=True)
        for j,((i,sat),m) in enumerate(selected):
            p=sub/('%d_%d.tsv'%(i,sat))
            if p.exists():continue
            rows=evaluate(i,sat,n,w)
            save(p,'seed route retained threshold rate mean q10 q25 q50 q75 q90 reciprocal',rows)
            print(j+1,len(selected),i,sat,len(rows),round(time.monotonic()-start,1),flush=True)
