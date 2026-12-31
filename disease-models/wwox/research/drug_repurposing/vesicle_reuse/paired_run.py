"""One CPU. Stage prefix reusable after interruption. All inputs required for a stage."""
from pathlib import Path
import itertools, subprocess,sys,hashlib,time,shutil
root=Path(__file__).resolve().parent
def grid(stage):
    cells=[(24,1,10),(24,1,30),(64,3,10),(64,3,30)]
    for s,b,l in itertools.product((1,.95,.8,0),(0,.03,.3,1),(0,1,5,15)):
        phase='original' if s==1 and l==0 else 'coat' if s==1 else 'mix' if l==0 else 'both'
        if phase==stage:
            for a in cells:yield (*a,b,l,s)
def run(work,stage,trials,seed):
    binary=work/'paired'
    sp=['g++','-std=c++17','-Wall','-Wextra','-O3',str(root/'paired.cpp'),'-o',str(binary)]
    subprocess.run(sp,check=True)
    (work/'runs').mkdir(exist_ok=True)
    n=0
    for i,setting in enumerate(grid(stage)):
        if shutil.disk_usage(work).free<60*2**20:raise RuntimeError('disk headroom')
        stem=work/'runs'/f'{stage}_{trials}_{seed}_{i}'
        spec=' '.join(map(str,setting))+'\n'
        digest=hashlib.sha256((root/'paired.cpp').read_bytes()+spec.encode())
        for s in ('Baf','Con','Diph','SidK'):digest.update((work/'inputs'/(s+'.txt')).read_bytes())
        done=stem.with_suffix('.sha256')
        out=stem.with_suffix('.tsv')
        if out.exists() and done.exists():
            copy=digest.copy()
            copy.update(out.read_bytes())
            assert copy.hexdigest()==done.read_text().strip()
            continue
        lines=[]
        for j,s in enumerate(('Baf','Con','Diph','SidK')):
            p=subprocess.run([str(binary),str(work/'inputs'),s,str(trials),str(seed),str(j)],input=spec,text=True,capture_output=True,check=True)
            data=p.stdout.splitlines()
            assert len(data)==113
            lines+=data[1 if j else 0:]
        tmp=out.with_suffix('.partial')
        tmp.write_text('\n'.join(lines)+'\n')
        digest.update(tmp.read_bytes())
        tmp.replace(out)
        done.write_text(digest.hexdigest()+'\n')
        n+=1
        print(time.strftime('%F %T',time.gmtime()),stage,i,setting,digest.hexdigest()[:14],flush=True)
    print('finished',stage,n,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
