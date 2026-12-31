"""Cross persistent rotation with ordinary reuse, same demands for both classes. No secret outcome selection."""
from observed import *
from pathlib import Path
import subprocess as sp
def run(path,folder,n):
    folder.mkdir(exist_ok=True)
    src=Path(__file__).with_name('reuse.cpp')
    data=list(extract(path))
    for label,flags in [('rotate',['-DOLDEST']),('rotate16',['-DOLDEST','-DEXTRA_TRAINS']),('ordinary16',['-DEXTRA_TRAINS'])]:
        sp.run(['g++','-O3','-Wall','-Wextra','-std=c++17','-DSHARED_INTERVAL',*flags,str(src),'-o',str(folder/'rot')],check=True)
        for j,key in enumerate(cols):
            final=folder/f'{label}_{key}_{n}.tsv'
            if final.exists():continue
            txt=''.join(f'{key} {int(mode=="ON")} {int(v)}\n'for series,mode,period,_,_,a,_u,_v in data if series==key and period=='pre' for v in a)
            tmp=final.with_suffix('.partial')
            with tmp.open('w')as f:
                sp.run([str(folder/'rot'),str(j),str(n)],input=txt,text=True,stdout=f,check=True)
            assert len(tmp.read_text().splitlines())==5761
            tmp.replace(final);print(label,key,n,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]))
