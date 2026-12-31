"""Generate scratch-only durations and run serial scenarios, independently restartable by case."""
from observed import *
from pathlib import Path
import subprocess as sp
def run(path,folder,n,variable=False):
    folder.mkdir(exist_ok=True)
    src=Path(__file__).with_name('reuse.cpp')
    flags=['-DSHARED_INTERVAL'] if variable else []
    sp.run(['g++',*flags,'-O3','-Wall','-Wextra','-std=c++17',str(src),'-o',str(folder/'reuse')],check=True)
    data=list(extract(path))
    for j,key in enumerate(cols):
        final=folder/f'{key}_{n}.tsv'
        if final.exists():continue
        txt=''.join(f'{key} {int(mode=="ON")} {int(v)}\n'for label,mode,period,_,_,a,_u,_v in data if label==key and period=='pre' for v in a)
        tmp=final.with_suffix('.partial')
        with tmp.open('w')as f:
            sp.run([str(folder/'reuse'),str(j),str(n)],input=txt,text=True,stdout=f,check=True)
        assert len(tmp.read_text().splitlines())==(5761 if variable else 10369)
        tmp.replace(final);print(key,n,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),sys.argv[4:]==['variable'])
