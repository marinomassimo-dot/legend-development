"""Generate scratch-only durations and run serial scenarios, independently restartable by case."""
from observed import *
from pathlib import Path
import subprocess as sp
def run(path,folder,n,variable=False):
    folder.mkdir(exist_ok=True)
    src=Path(__file__).with_name('empirical_load.cpp')
    flags=[]
    sp.run(['g++',*flags,'-O3','-Wall','-Wextra','-std=c++17',str(src),'-o',str(folder/'reuse')],check=True)
    data=list(extract(path))
    for j,key in enumerate(cols):
        final=folder/f'{key}_{n}.tsv'
        if final.exists():continue
        ranks=(np.arange(8192)+0.5)/8192
        txt=''
        for label,mode,period,win,_,arr,_u,_v in data:
            if label!=key:continue
            for balanced in (0,1):
                a=np.sort(arr)
                weight=np.maximum(0,(600-a)/(win-a)) if balanced else np.ones_like(a)
                q=a[np.searchsorted(weight.cumsum()/weight.sum(),ranks)]
                lane=2*balanced+int(period=='post')
                txt+=''.join(f'{key} {int(mode=="ON")} {lane} {int(v)}\n'for v in q)
        tmp=final.with_suffix('.partial')
        with tmp.open('w')as f:
            sp.run([str(folder/'reuse'),str(j),str(n)],input=txt,text=True,stdout=f,check=True)
        assert len(tmp.read_text().splitlines())==(19201)
        tmp.replace(final);print(key,n,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),sys.argv[4:]==['variable'])
