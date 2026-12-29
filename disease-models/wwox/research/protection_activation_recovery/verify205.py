"""Numerical checks of fixed mixture geometry independent of Wwox values.
python3 verify205.py OUTPUT
"""
from mix205 import *
def verify(out):
    rng=np.random.default_rng(20261229);rows=[]
    for i in range(120):
        r,d=np.exp(rng.normal(size=(2,7)))
        if i%20==0:r=np.ones(7)
        if i%20==1:d=np.ones(7)
        l,h,j,k=envelope(d[None,:],r[None,:])
        samples=rng.dirichlet(np.ones(7)*[0.05,0.5,2][i%3],20000)
        y=(samples@(r*d))/(samples@d)/(samples@r)
        assert np.all(y>=l.item()-1e-10)and np.all(y<=h.item()+1e-10)
        assert abs(l.item()-witness(d,r,j.item())[0])<1e-10
        assert abs(h.item()-witness(d,r,k.item())[0])<1e-10
        f,g,_,_=envelope((1/d)[None,:],r[None,:])
        assert abs(l.item()*g.item()-1)<1e-10 and abs(h.item()*f.item()-1)<1e-10
        rows.append([i,l.item(),min(y),max(y),h.item()])
    save(out,'verification','case lower_minimum lowest_found highest_found upper_maximum',rows)
if __name__=='__main__':verify(Path(sys.argv[1]))
