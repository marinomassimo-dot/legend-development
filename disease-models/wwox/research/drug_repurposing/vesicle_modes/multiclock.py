"""Model multiple pumping opportunities, with per-series and per-origin resumption."""
from observed import *
import subprocess as sp
def run(path,folder,n):
    folder.mkdir(exist_ok=True)
    src=Path(__file__).with_name('multipump.cpp')
    sp.run(['g++','-O3','-Wall','-Wextra','-std=c++17',str(src),'-o',str(folder/'multiclock')],check=True)
    data=list(extract(path))
    for j,key in enumerate(cols):
        txt=''.join(f'{key} {int(mode=="ON")} {int(v)}\n'for label,mode,period,_,_,a,_u,_v in data if label==key and period=='pre' for v in a)
        for start in range(3):
            final=folder/f'{key}_{n}_{start}.tsv'
            if final.exists():continue
            tmp=final.with_suffix('.partial')
            with tmp.open('w')as f:
                sp.run([str(folder/'multiclock'),str(n),str(j),str(start)],input=txt,text=True,stdout=f,check=True)
            assert len(tmp.read_text().splitlines())==2689
            tmp.replace(final);print(key,n,start,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]))
