"""Public M1 timing after a first event. Reuse 383 inputs and checksum checks. CACHE SCRATCH DEST."""
from early383 import *
def relative(v,hz,u,ref):
    def index(ms):return round(ms*hz/1000)
    s,e=index(100),index(700)
    assert np.isclose(np.median(v[:s]),u['v'],atol=.01)
    main=np.asarray(detect(v,hz,s,e))*1000/hz
    k,p=find_peaks(v[s:e],distance=index(1),prominence=5,wlen=2*index(3)+1)
    k+=s
    prom=p['prominences']
    h=max(index(.1),1)
    dv=(v[h:]-v[:-h])*hz/(1000*h)
    slope=np.array([max(dv[max(0,j-index(1.5)):j])for j in k])
    result=[]
    for d,spk in enumerate([main,*[(k[(slope>=j)&(prom>=j)]-s)*1000/hz for j in [20,40]]]):
        assert sum(spk<100)==ref['0'][d] and sum(spk>=500)==ref['500'][d]
        result.append([float(t)for t in spk])
    return result
if __name__=='__main__':
    import early383
    early383.profile=relative
    prepare(*map(Path,sys.argv[1:4]),int(sys.argv[4])if len(sys.argv)>4 else 2)
