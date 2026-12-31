"""Generate scratch-only durations and run serial scenarios, independently restartable by case."""
from observed import *
from pathlib import Path
import subprocess as sp
def run(path,folder,n,variable=False):
    folder.mkdir(exist_ok=True)
    src=Path(__file__).with_name('retention.cpp')
    flags=[]
    sp.run(['g++',*flags,'-O3','-Wall','-Wextra','-std=c++17',str(src),'-o',str(folder/'reuse')],check=True)
    data=list(extract(path))
    schedule=sorted({(int(r['pool']),float(r['rate']),int(r['gap']),policy) for r in tsv('window_cases.tsv') if r['rule']=='separate' and r['bouts']=='16' and r['pass']=='1' and float(r['bonus'])==0 for policy in range(14)})
    assert schedule
    for j,key in enumerate(cols):
        final=folder/f'{key}_{n}.tsv'
        if final.exists():continue
        txt=''.join(f'{key} {int(mode=="ON")} {int(v)}\n'for label,mode,period,_,_,a,_u,_v in data if label==key and period=='pre' for v in a)
        txt=str(len(txt.splitlines()))+'\n'+txt+''.join(' '.join(map(str,v))+'\n'for v in schedule)
        tmp=final.with_suffix('.partial')
        with tmp.open('w')as f:
            sp.run([str(folder/'reuse'),str(j),str(n)],input=txt,text=True,stdout=f,check=True)
        assert len(tmp.read_text().splitlines())==(1+len(schedule)*34*4*2)
        tmp.replace(final);print(key,n,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),sys.argv[4:]==['variable'])
