"""Public UCSC processed expression vectors for alternative routes, selected by name."""
from tools_vt import *
import subprocess,json,zlib
genes='Pfkfb3 Pgls Me1 Idh1 Mthfd1 Fzr1 Tkt Taldo1 Gpi1 Hk1 Aldoa Pkm Txnrd1'.split()
extra=genes[:9]
def fetch(p,d):
    ix=json.loads((p/'index.json').read_text())
    d.mkdir(exist_ok=True)
    for k in extra:
        if k not in ix:print(k,'absent');continue
        pos,size=ix[k]
        f=d/(k+'.bin')
        if not f.exists():
            u='https://cells.ucsc.edu/whole-brain-perturb/exprMatrix.bin'
            v=subprocess.check_output(['curl','-fsSL','--max-filesize',str(size+2048),'--retry','2','--max-time','210','-r',f'{pos}-{pos+size-1}',u])
            assert len(v)==size
            h=zlib.decompress(v)
            assert h[2:2+int.from_bytes(h[:2],'little')].decode()==k
            f.write_bytes(v)
        print(k,sha(f)[:10],flush=True)
if __name__=='__main__':fetch(*map(Path,sys.argv[1:]))
