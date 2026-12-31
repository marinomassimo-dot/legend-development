"""Re-read sparse inputs on request and verify any cache before it can enter the replay."""
from pathlib import Path
import numpy as np,sys,hashlib
from inputs import nu
def run(folder):
    for line in (Path(__file__).parent/'nuc.sha256').read_text().splitlines():
        h,n=line.split()
        with (folder/n).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==h
    g,_,a,k,_=nu.read(folder)
    assert a.shape==(31017,6102)and k.sum()==2920 and a.sum()==35140164
    p=folder/'matrix-cache.npz'
    if not p.exists():
        with p.open('xb')as handle:np.savez_compressed(handle,genes=g,counts=a,ko=k)
    with np.load(p)as d:
        for name,value in [('genes',g),('counts',a),('ko',k)]:
            assert np.array_equal(d[name],value),name
    print('Sparse public matrices and cached fields agree, including row and group order.')
if __name__=='__main__':run(Path(sys.argv[1]))
