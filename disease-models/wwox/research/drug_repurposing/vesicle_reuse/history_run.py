"""One worker with per-setting input and output seals. No earlier fitted clocks."""
from paired_run import *
def settings():
    for lag,block in [(0,0),(5,0),(5,1),(15,0),(15,1)]:
        for bg in (.03,.3):
            for n,r,g in [(24,1,10),(24,1,30),(64,3,10),(64,3,30)]:
                yield n,r,g,bg,lag,block
def location(work,key,trials,seed):
    return work/'history_runs'/('_'.join(map(str,(*key,trials,seed)))+'.txt')
def seal(work,key,trials,seed):
    h=hashlib.sha256(str((key,trials,seed)).encode())
    for name in ('paired.cpp','history.cpp'):h.update((root/name).read_bytes())
    for name in ('Baf','Con','Diph','SidK'):h.update((work/'inputs'/(name+'.txt')).read_bytes())
    return h
def verify(work,key,trials,seed):
    path=location(work,key,trials,seed)
    h=seal(work,key,trials,seed)
    h.update(path.read_bytes())
    assert path.with_suffix('.sha256').read_text().strip()==h.hexdigest(),path
    return path
def compute(work,trials):
    (work/'history_runs').mkdir(exist_ok=True)
    subprocess.run(['g++','-std=c++17','-Wall','-Wextra','-O3',str(root/'history.cpp'),'-o',str(work/'history')],check=True)
    for i,k in enumerate(settings()):
        for seed in [977135,316904]:
            path=location(work,k,trials,seed)
            if path.exists() and path.with_suffix('.sha256').exists():
                verify(work,k,trials,seed);continue
            if shutil.disk_usage(work).free<80*2**20:raise RuntimeError('disk headroom')
            line=subprocess.check_output([str(work/'history'),str(work/'inputs'),*map(str,(*k,trials,seed))])
            assert len(line.splitlines())==896
            h=seal(work,k,trials,seed);h.update(line)
            path.write_bytes(line);path.with_suffix('.sha256').write_text(h.hexdigest()+'\n')
            print(time.strftime('%F %T',time.gmtime()),i,k,seed,h.hexdigest()[:10],flush=True)
    print('history complete',flush=True)
if __name__=='__main__':compute(Path(sys.argv[1]),int(sys.argv[2]))
