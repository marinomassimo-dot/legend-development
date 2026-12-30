"""Conditional reference precision and known-mixture control. Resample cells jointly within class and depth."""
from marker_model import *
import os,json,hashlib
def sampled(x,obs,N,rng):
    q,cls,w,v=obs
    m=np.zeros((N,)+x.shape)
    for j in range(len(x)):
        for t in range(5):
            ix=np.flatnonzero((q==t)&(cls==j)&(w>0))
            if not len(ix):continue
            val=v[ix]; sw=w[ix]
            assert np.allclose(sw,sw[0])
            den=np.sum(w[cls==j])
            for i in range(0,N,10):
                h=min(N-i,10)
                m[i:i+h,j]+=val[rng.integers(len(ix),size=(h,len(ix)))].sum(1)*sw[0]/den
    return m
def benchmark(x):
    # move 15 points of RNA from VGLUT to GABA while leaving the other classes at equal share
    a=np.full(len(x),.6/(len(x)-1));a[0]=.4
    b=a.copy();b[0]-=.15;b[1]+=.15
    assert min(a)>.05 and np.max(x,axis=0).min()>0
    return (b@x)/(a@x)
def main(d,out,N=400):
    rng=np.random.default_rng(20261230)
    key,lo,hi=next(target(out/'primary'))
    assert key==('raw','all')
    rows=[];checks=[]
    def stats(x):return [np.isnan(x).sum(),np.isfinite(x).sum(),(x<=.3000001).sum()]
    folder=os.getenv('RESAMPLE_CACHE')
    for k,x,r in input_data(d):
        study,z=k[:2]
        draws=sampled(x,r,N,rng)
        # Re-generate draws to keep the generator state identical on resume.
        if folder:
            signature=hashlib.sha256(Path(__file__).read_bytes()+Path(__file__).with_name('broad.py').read_bytes()+
                Path(__file__).with_name('marker_model.py').read_bytes()+draws.tobytes()+lo.tobytes()+hi.tobytes()).hexdigest()
            cache=Path(folder)/(str(z)+'-'+signature+'.json')
            if cache.exists():
                a,c=json.loads(cache.read_text())
                rows.extend(a);checks.extend(c)
                print('reused',study,z,flush=True)
                continue
        left,right=len(rows),len(checks)
        # disjoint halves of independent resamples, shared original reference
        for g,b in panels():
            cols=b+[5,6]
            direct=benchmark(x[:,cols])
            assert measure(x[:,cols],direct,direct,.05)<.150001
            for floor in [.01,.05]:
                a=np.array([evaluate(u,b,lo,hi,floor) for u in draws])
                y=evaluate(x,b,lo,hi,floor)
                rows.append([study,z,g,floor,N,*[int(t<=.3000001) for t in y],*[v for row in a.T for v in stats(row)]])
            ok=[]
            for i,u in enumerate(draws[:N//2]):
                if np.min(u[:,cols].max(0))<=0:continue
                probe=benchmark(u[:,cols])
                ok.append(measure(draws[i+N//2][:,cols],probe/1.25,probe*1.25,.05))
            checks.append([study,z,g,N//2,len(ok),*stats(np.array(ok))])
        if folder:
            tmp=cache.with_suffix('.partial')
            tmp.write_text(json.dumps([rows[left:],checks[right:]],default=int))
            tmp.replace(cache)
        print('finished',study,z,flush=True)
    tab(out/'reference_draws.tsv','study stratum panel floor N base plus8 plus10 joint '+' '.join(a+'_'+b for a in ['base','plus8','plus10','joint'] for b in ['missing','fit','tv30']),rows)
    tab(out/'injected.tsv','study stratum panel pairs source_ok missing fit tv30',checks)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
